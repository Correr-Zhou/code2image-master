"""Read-only font discovery; appearance metadata never changes asset receipts."""
import hashlib
import json
import os
from pathlib import Path
import re

from font_support import FontError, validate_entry


def load_catalog(root):
    root = Path(root)
    manifest = json.loads((root / 'fonts/manifest.json').read_text())
    catalog = json.loads((root / 'fonts/catalog.json').read_text())
    entries, guidance = {}, {}
    for data in (manifest, catalog):
        if not isinstance(data, dict) or data.get('schemaVersion') != 1 or not isinstance(data.get('fonts'), list):
            raise FontError('FONT_MANIFEST_INVALID', 'Expected font manifest/catalog schemaVersion 1', 2)
    for entry in manifest['fonts']:
        validate_entry(entry)
        if entry['id'] in entries:
            raise FontError('FONT_MANIFEST_INVALID', 'Duplicate font ID', 2)
        entries[entry['id']] = entry
    for item in catalog['fonts']:
        if not isinstance(item, dict) or item.get('id') not in entries or item['id'] in guidance:
            raise FontError('FONT_CATALOG_INVALID', 'Unknown or duplicate catalog font ID', 2)
        if not isinstance(item.get('common'), bool) or not all(isinstance(item.get(k), str) and item[k] for k in ['category', 'summary']):
            raise FontError('FONT_CATALOG_INVALID', 'Expected category, summary and common flag', 2)
        for key in ['languages', 'roles', 'tags', 'pairWith']:
            if not isinstance(item.get(key), list) or not all(isinstance(v, str) and v for v in item[key]):
                raise FontError('FONT_CATALOG_INVALID', 'Expected string list: ' + key, 2)
        for key, allowed in [('preferredRoles', 'roles'), ('preferredLanguages', 'languages')]:
            values = item.get(key, [])
            if not isinstance(values, list) or not all(isinstance(v, str) and v in item[allowed] for v in values):
                raise FontError('FONT_CATALOG_INVALID', 'Expected a subset of ' + allowed + ': ' + key, 2)
        if not set(item['pairWith']).issubset(entries):
            raise FontError('FONT_CATALOG_INVALID', 'Unknown pairing ID', 2)
        guidance[item['id']] = item
    if entries.keys() != guidance.keys():
        raise FontError('FONT_CATALOG_INVALID', 'Each registered font needs selection guidance', 2)
    return entries, guidance


def _language(value):
    value = value.replace('_', '-').lower()
    if value == 'zh' or value.startswith(('zh-hans', 'zh-cn', 'zh-sg')):
        return 'zh-hans'
    if value.startswith('zh'):
        return 'zh-hant' if value.startswith(('zh-hant', 'zh-tw', 'zh-hk', 'zh-mo')) else value
    return value.split('-')[0]


def _availability(entry, root, cache_root, local_dir):
    candidates = []
    if local_dir is not None:
        for directory in [Path(local_dir) / entry['id'], Path(local_dir)]:
            candidates.append(('project', directory / entry['font']['filename'], directory / entry['license']['filename']))
    if entry['font'].get('bundledPath') and entry['license'].get('bundledPath'):
        candidates.append(('bundled', root / entry['font']['bundledPath'], root / entry['license']['bundledPath']))
    hint = os.environ.get('CODE2IMAGE_BUNDLE')
    if hint:
        try:
            receipt = json.loads(Path(hint).read_text())
            if receipt.get('kind') == 'code2image-conda-bundle' and receipt.get('status') == 'ready':
                item = receipt['fonts']['entries'][entry['id']]
                candidates.append(('bundled', Path(item['path']), Path(item['licensePath'])))
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            pass
    key = hashlib.sha256((entry['font']['sha256'] + entry['license']['sha256'] + entry['font']['filename'] + entry['license']['filename']).encode()).hexdigest()
    candidates.append(('cached', cache_root / key / entry['font']['filename'], cache_root / key / entry['license']['filename']))
    for origin, font, license_file in candidates:
        if font.is_file() and license_file.is_file():
            return {'availability': origin, 'availablePath': str(font.resolve()), 'estimatedDownloadBytes': 0}
    sizes = [entry[k].get('bytes') for k in ['font', 'license']]
    return {'availability': 'on-demand', 'availablePath': None,
            'estimatedDownloadBytes': sum(sizes) if all(isinstance(n, int) for n in sizes) else None}


def search_fonts(entries, guidance, root, query='', lang=None, role=None, category=None,
                 limit=5, include_specialty=False, cache_root=None, local_dir=None):
    if not 1 <= limit <= 20:
        raise FontError('CLI_USAGE', 'Font search limit must be between 1 and 20', 2)
    root = Path(root).resolve()
    cache_root = Path(cache_root) if cache_root else Path(os.environ.get('XDG_CACHE_HOME', str(Path.home() / '.cache'))) / 'code2image/fonts'
    query = query.casefold().strip()
    words = re.findall(r'[\w-]+', query)
    matches = []
    for key, entry in entries.items():
        item = guidance[key]
        if not include_specialty and not item['common']:
            continue
        if lang and _language(lang) not in {_language(v) for v in item['languages']}:
            continue
        if role and role not in item['roles'] or category and category != item['category']:
            continue
        search_text = ' '.join([key, entry['family'], entry['face'], item['category'], item['summary'], *item['tags'], *item['roles']]).casefold()
        if words and not all(word in search_text for word in words):
            continue
        hit = {k: entry[k] for k in ['id', 'family', 'face', 'weight', 'defaultInstall']}
        hit.update({k: item[k] for k in ['category', 'languages', 'roles', 'summary', 'pairWith', 'common']})
        hit['preferredRoles'] = item.get('preferredRoles', [])
        hit['preferredLanguages'] = item.get('preferredLanguages', item['languages'])
        hit.update(fontBytes=entry['font'].get('bytes'), **_availability(entry, root, cache_root, local_dir))
        matches.append(hit)
    if role == 'title':
        matches.sort(key=lambda h: (
            h['id'] != query,
            bool(lang) and _language(lang) not in {_language(v) for v in h['preferredLanguages']},
            role not in h['preferredRoles'],
            h['availability'] == 'on-demand', h['estimatedDownloadBytes'] or 0, h['id']))
        families, first_faces, other_faces = set(), [], []
        for hit in matches:
            family = hit['family'].casefold()
            (other_faces if family in families else first_faces).append(hit)
            families.add(family)
        matches = first_faces + other_faces
    else:
        matches.sort(key=lambda h: (h['id'] != query, h['availability'] == 'on-demand',
                                    not h['defaultInstall'], h['estimatedDownloadBytes'] or 0, h['id']))
    return {'schemaVersion': 1, 'status': 'success', 'count': min(limit, len(matches)),
            'matchedCount': len(matches), 'hits': matches[:limit],
            'note': 'Read-only candidates. Title shortlists prioritize primary language, intended role and distinct families before resource convenience; recommendations are not a visual verdict. Availability is a file-presence hint; prepare verifies hashes and licenses. Inspect actual text for coverage and layout.'}
