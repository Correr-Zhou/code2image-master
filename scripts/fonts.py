#!/usr/bin/env python3
"""Discover suitable fonts, prepare selected project assets, or inspect character coverage."""
import argparse
import json
import os
from pathlib import Path
import sys
from font_support import FontError, inspect_font, prepare_font, validate_entry
ROOT = Path(__file__).resolve().parents[1]
class Parser(argparse.ArgumentParser):
    def error(self, message): raise FontError('CLI_USAGE', message, 2)
def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    parser = Parser(description=__doc__); commands = parser.add_subparsers(dest='command', required=True, parser_class=Parser)
    inspect = commands.add_parser('inspect'); inspect.add_argument('--font', required=True); inspect.add_argument('--text-file', required=True); inspect.add_argument('--lang'); inspect.add_argument('--json', action='store_true')
    prepare = commands.add_parser('prepare'); prepare.add_argument('font_id'); prepare.add_argument('--to', required=True); prepare.add_argument('--cache-root'); prepare.add_argument('--json', action='store_true')
    search = commands.add_parser('search', help='Read-only common font candidates; no downloads')
    search.add_argument('query', nargs='?', default=''); search.add_argument('--lang')
    search.add_argument('--role', choices=['title', 'body', 'caption', 'signage'])
    search.add_argument('--category', choices=['sans', 'serif', 'mono', 'rounded', 'handwriting', 'display'])
    search.add_argument('--limit', type=int, default=5); search.add_argument('--include-specialty', action='store_true')
    search.add_argument('--cache-root'); search.add_argument('--local-dir'); search.add_argument('--json', action='store_true')
    show = commands.add_parser('show', help='Read selection guidance and exact resource metadata')
    show.add_argument('font_id'); show.add_argument('--json', action='store_true')
    try:
        args = parser.parse_args(argv)
        if args.command == 'inspect': result = inspect_font(Path(args.font), Path(args.text_file).read_text(encoding='utf-8'), args.lang)
        elif args.command in {'search', 'show'}:
            from font_catalog import load_catalog, search_fonts
            entries, guidance = load_catalog(ROOT)
            if args.command == 'search':
                result = search_fonts(entries, guidance, ROOT, args.query, args.lang, args.role,
                                      args.category, args.limit, args.include_specialty,
                                      args.cache_root, args.local_dir)
            else:
                if args.font_id not in entries: raise FontError('FONT_NOT_FOUND', 'Unknown font ID: ' + args.font_id, 2)
                result = {'schemaVersion': 1, 'status': 'success', 'entry': entries[args.font_id], 'guidance': guidance[args.font_id]}
        else:
            manifest = json.loads((ROOT / 'fonts/manifest.json').read_text())
            if not isinstance(manifest, dict) or manifest.get('schemaVersion') != 1 or not isinstance(manifest.get('fonts'), list): raise FontError('FONT_MANIFEST_INVALID', 'Expected font manifest schemaVersion 1', 2)
            entries = {}
            for entry in manifest['fonts']:
                validate_entry(entry)
                if entry['id'] in entries: raise FontError('FONT_MANIFEST_INVALID', 'Duplicate font ID', 2)
                entries[entry['id']] = entry
            if args.font_id not in entries: raise FontError('FONT_NOT_FOUND', 'Unknown font ID: ' + args.font_id, 2)
            cache = Path(args.cache_root) if args.cache_root else Path(os.environ.get('XDG_CACHE_HOME', str(Path.home() / '.cache'))) / 'code2image/fonts'
            result = prepare_font(entries[args.font_id], Path(args.to), cache, ROOT)
        if args.json or args.command == 'show': print(json.dumps(result, ensure_ascii=False))
        elif args.command == 'search':
            for hit in result['hits']: print(f"{hit['id']}: {hit['family']} {hit['face']} / {hit['availability']} / {hit['summary']}")
            if not result['hits']: print('No matching registered fonts; adjust filters or inspect a suitable existing font.')
        else: print(f"{result['status']}: " + str(result.get('path', result.get('coverage', ''))))
        return 0
    except KeyboardInterrupt:
        result = {'schemaVersion': 1, 'status': 'failed', 'error': {'code': 'FONT_CANCELLED', 'message': 'Font preparation interrupted; no ready target published.'}}; code = 1
    except (FontError, OSError, ValueError, TypeError) as error:
        result = {'schemaVersion': 1, 'status': 'failed', 'error': {'code': error.code if isinstance(error, FontError) else 'FONT_IO', 'message': str(error).splitlines()[0][:1000]}}; code = error.exit_code if isinstance(error, FontError) else 1
    print(json.dumps(result, ensure_ascii=False) if '--json' in argv else result['error']['code'] + ': ' + result['error']['message'])
    return code
if __name__ == '__main__': sys.exit(main())
