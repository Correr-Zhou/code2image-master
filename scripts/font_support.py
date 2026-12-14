"""Inspect font coverage and prepare verified, project-local font resources."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import tempfile
import unicodedata
import urllib.request
from urllib.parse import urlparse

class FontError(Exception):
    def __init__(self, code, message, exit_code=1):
        self.code, self.exit_code = code, exit_code
        super().__init__(message)

def sha(file):
    digest = hashlib.sha256()
    with Path(file).open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''): digest.update(chunk)
    return digest.hexdigest()

def inspect_font(font_path: Path, text: str, lang: str | None = None) -> dict:
    try:
        from fontTools.ttLib import TTFont
    except ImportError as error:
        raise FontError('FONTTOOLS_MISSING', 'Use an environment with fonttools; complete setup already includes it.') from error
    font_path = Path(font_path)
    try:
        digest = sha(font_path)
        with TTFont(font_path, lazy=True) as face: cmap = face.getBestCmap() or {}
    except Exception as error:
        if isinstance(error, FontError): raise
        raise FontError('FONT_INVALID', 'Cannot read a valid single-face font: ' + str(font_path)) from error
    ignored = {ord(c) for c in text if unicodedata.category(c) in {'Cc', 'Cf'}
               or 0xFE00 <= ord(c) <= 0xFE0F or 0xE0100 <= ord(c) <= 0xE01EF}
    missing = {ord(c) for c in text if ord(c) not in ignored and ord(c) not in cmap}
    return {'schemaVersion': 1, 'status': 'inspected', 'fontSha256': digest, 'language': lang,
            'coverage': 'missing' if missing else 'complete',
            'missingCodepoints': [f'U+{c:04X}' for c in sorted(missing)],
            'ignoredCodepoints': [f'U+{c:04X}' for c in sorted(ignored)], 'shaping': 'not-measured'}

def validate_entry(entry):
    if not isinstance(entry, dict) or not re.fullmatch(r'[a-z0-9][a-z0-9._-]*', str(entry.get('id', ''))):
        raise FontError('FONT_MANIFEST_INVALID', 'Expected a stable font ID', 2)
    for field in ['family', 'version', 'face']:
        if not isinstance(entry.get(field), str) or not entry[field].strip():
            raise FontError('FONT_MANIFEST_INVALID', 'Missing font ' + field, 2)
    for field in ['font', 'license']:
        asset = entry.get(field)
        if not isinstance(asset, dict): raise FontError('FONT_MANIFEST_INVALID', 'Missing ' + field, 2)
        filename = asset.get('filename')
        if not isinstance(filename, str) or not filename or filename in {'.', '..', 'source.json'} or Path(filename).name != filename or '\\' in filename:
            raise FontError('FONT_MANIFEST_INVALID', 'Asset filename must be a simple basename', 2)
        if not re.fullmatch('[0-9a-f]{64}', str(asset.get('sha256', ''))): raise FontError('FONT_MANIFEST_INVALID', 'Expected SHA-256', 2)
        if not isinstance(asset.get('url'), str) or urlparse(asset['url']).scheme not in {'http', 'https'}:
            raise FontError('FONT_MANIFEST_INVALID', 'Expected HTTP(S) font source', 2)
    if entry['font']['filename'] == entry['license']['filename']:
        raise FontError('FONT_MANIFEST_INVALID', 'Font and license filenames must differ', 2)

def _verified(directory, entry):
    for field in ['font', 'license']:
        asset = entry[field]
        if sha(directory / asset['filename']) != asset['sha256']:
            raise FontError('FONT_HASH_MISMATCH', 'Font resource changed: ' + field)

def _lock(directory):
    try: directory.mkdir()
    except FileExistsError as error: raise FontError('FONT_BUSY', 'Another writer owns ' + str(directory)) from error

def _download(asset, target):
    try:
        request = urllib.request.Request(asset['url'], headers={'User-Agent': 'code2image-fonts', 'Accept': 'application/vnd.github.raw+json'})
        with urllib.request.urlopen(request, timeout=30) as response, target.open('xb') as stream:
            shutil.copyfileobj(response, stream, 1024 * 1024)
    except (OSError, ValueError) as error:
        raise FontError('FONT_DOWNLOAD_FAILED', 'Could not retrieve ' + asset['url']) from error

def _bundle_file(entry, field):
    hint = os.environ.get('CODE2IMAGE_BUNDLE')
    if not hint: return None
    try:
        receipt = json.loads(Path(hint).read_text())
        if not isinstance(receipt, dict): return None
        if receipt.get('kind') != 'code2image-conda-bundle' or receipt.get('status') != 'ready': return None
        font_info = receipt.get('fonts')
        if not isinstance(font_info, dict) or not isinstance(font_info.get('entries'), dict): return None
        item = font_info['entries'].get(entry['id'])
        if not isinstance(item, dict): return None
        file = Path(item['path' if field == 'font' else 'licensePath'])
        return file if file.is_file() and sha(file) == entry[field]['sha256'] else None
    except (OSError, ValueError, KeyError, TypeError): return None

def _asset(entry, field, root, target):
    asset = entry[field]
    if asset.get('bundledPath'):
        source = (root / asset['bundledPath']).resolve()
        if not source.is_relative_to(root): raise FontError('FONT_MANIFEST_INVALID', 'Bundled font must stay within its source root', 2)
        if source.exists():
            if sha(source) != asset['sha256']: raise FontError('FONT_HASH_MISMATCH', 'Bundled ' + field + ' differs from its declaration')
            shutil.copyfile(source, target); return 'bundled'
    source = _bundle_file(entry, field)
    if source is not None: shutil.copyfile(source, target); return 'bundled'
    _download(asset, target); return 'download'

def _result(entry, target, source):
    return {'schemaVersion': 1, 'status': 'ready', 'fontId': entry['id'],
            'path': str(target / entry['font']['filename']), 'sha256': entry['font']['sha256'],
            'licensePath': str(target / entry['license']['filename']), 'sourceRecordPath': str(target / 'source.json'), 'source': source}

def prepare_font(entry: dict, destination: Path, cache_root: Path, repository_root: Path) -> dict:
    validate_entry(entry)
    destination, cache_root, root = Path(destination).absolute(), Path(cache_root).absolute(), Path(repository_root).resolve()
    destination.mkdir(parents=True, exist_ok=True); target = destination / entry['id']
    if os.path.lexists(target):
        try:
            if target.is_symlink() or json.loads((target / 'source.json').read_text())['entry'] != entry:
                raise FontError('FONT_TARGET_EXISTS', 'Existing font target is preserved: ' + str(target))
            _verified(target, entry)
            return _result(entry, target, 'cache')
        except (OSError, ValueError, KeyError) as error:
            raise FontError('FONT_TARGET_EXISTS', 'Existing font target is preserved: ' + str(target)) from error
    target_lock = destination / (entry['id'] + '.lock'); _lock(target_lock)
    staging = None
    try:
        cache_root.mkdir(parents=True, exist_ok=True)
        cache_key = hashlib.sha256((entry['font']['sha256'] + entry['license']['sha256'] + entry['font']['filename'] + entry['license']['filename']).encode()).hexdigest()
        cached = cache_root / cache_key; source = 'cache'
        if cached.exists(): _verified(cached, entry)
        else:
            cache_lock = cache_root / (cache_key + '.lock'); _lock(cache_lock)
            cache_staging = None
            try:
                cache_staging = Path(tempfile.mkdtemp(prefix='.font-', dir=cache_root))
                origins = [_asset(entry, field, root, cache_staging / entry[field]['filename']) for field in ['font', 'license']]
                _verified(cache_staging, entry); inspect_font(cache_staging / entry['font']['filename'], '')
                (cache_staging / 'verified.json').write_text(json.dumps({'font': entry['font']['sha256'], 'license': entry['license']['sha256']}))
                cache_staging.rename(cached); cache_staging = None
                source = 'download' if 'download' in origins else 'bundled'
            finally:
                if cache_staging is not None: shutil.rmtree(cache_staging)
                cache_lock.rmdir()
        staging = Path(tempfile.mkdtemp(prefix='.' + entry['id'] + '-', dir=destination))
        for field in ['font', 'license']: shutil.copyfile(cached / entry[field]['filename'], staging / entry[field]['filename'])
        _verified(staging, entry)
        (staging / 'source.json').write_text(json.dumps({'schemaVersion': 1, 'entry': entry, 'source': source}, ensure_ascii=False, indent=2) + '\n')
        staging.rename(target); staging = None
        return _result(entry, target, source)
    finally:
        if staging is not None: shutil.rmtree(staging)
        target_lock.rmdir()
