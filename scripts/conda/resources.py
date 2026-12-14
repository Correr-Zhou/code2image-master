"""Copy declared reference resources and prepare only the full bundle's CN/EN fonts."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys

DIRECTORIES = [
    'catalog', 'styles', 'references', 'fonts/assets',
    'examples', 'runtime/workbench-fonts', 'setup/full', 'assets', 'docs',
]
FILES = ['SKILL.md', 'README.md', 'LICENSE', 'THIRD_PARTY_NOTICES.md', 'fonts/manifest.json', 'fonts/catalog.json', 'fonts/README.md', 'scripts/c2i.mjs', 'scripts/fonts.py', 'scripts/font_support.py', 'scripts/font_catalog.py',
         'scripts/constraints.py', 'scripts/review_sheet.py',
         'scripts/install-conda.py', 'scripts/conda/resources.py', 'scripts/conda/probe.py', 'scripts/conda/probe.mjs',
         'runtime/README.md']
EXTENSIONS = {'.json', '.csv', '.npz', '.yml', '.md', '.txt', '.lock', '.py', '.c', '.cpp', '.hpp', '.mjs', '.cjs', '.js', '.html', '.css', '.svg', '.png', '.jpg', '.obj', '.mtl', '.ttf', '.otf', '.glsl', '.vert', '.frag'}
EXCLUDED = {'node_modules', '__pycache__', '.git', 'versions', 'generated', 'out'}

def _files(root):
    root = Path(root).resolve(); selected = set()
    for directory in DIRECTORIES:
        start = root / directory
        if not start.exists(): continue
        for current, folders, names in os.walk(start, followlinks=False):
            folders[:] = [n for n in folders if n not in EXCLUDED]
            for name in names:
                file = Path(current) / name
                if file.suffix in EXTENSIONS or name.startswith(('LICENSE', 'OFL')) or name == '.gitignore': selected.add(file)
    for name in FILES:
        file = root / name
        if file.is_file(): selected.add(file)
    return sorted(selected)

def _runtime_files(root: Path):
    root=Path(root).resolve(); selected=[]
    for name in ['package.json','package-lock.json','tsconfig.json']:
        file=root/'runtime'/name
        if file.is_file(): selected.append(file)
    for name in ['src','scripts']:
        directory=root/'runtime'/name
        if not directory.exists(): continue
        for current, folders, names in os.walk(directory,followlinks=False):
            folders[:]=[n for n in folders if n not in EXCLUDED]
            for filename in names:
                file=Path(current)/filename
                if file.suffix in {'.ts','.js','.mjs','.html','.css','.ttf','.json','.txt'}: selected.append(file)
    return sorted(selected)

def runtime_hashes(root: Path) -> dict[str,str]:
    root=Path(root).resolve(); result={}
    for file in _runtime_files(root):
        if file.is_symlink(): raise ValueError('Runtime build inputs must be regular files: '+str(file))
        result[file.relative_to(root).as_posix()]=hashlib.sha256(file.read_bytes()).hexdigest()
    return result

def copy_runtime(root: Path,destination: Path) -> None:
    root=Path(root).resolve(); destination=Path(destination)
    runtime_hashes(root)
    for file in _runtime_files(root):
        target=destination/file.relative_to(root/'runtime');target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(file,target)

def resource_hashes(root: Path) -> dict[str, str]:
    root = Path(root).resolve(); result = {}
    for file in _files(root):
        if file.is_symlink():
            if not file.resolve().is_relative_to(root): raise ValueError('Resource link must stay within source root: ' + str(file))
            data = ('symlink:' + os.readlink(file)).encode()
        else: data = file.read_bytes()
        result[file.relative_to(root).as_posix()] = hashlib.sha256(data).hexdigest()
    return result

def copy_resources(root: Path, destination: Path) -> None:
    root = Path(root).resolve(); destination = Path(destination).absolute()
    resource_hashes(root)  # Validate links before publishing any resource.
    for file in _files(root):
        target = destination / file.relative_to(root); target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(file, target, follow_symlinks=False)

def prepare_default_fonts(root: Path, destination: Path, cache_root: Path) -> dict:
    # Lazy import keeps bootstrap hashing/copying usable without host FontTools.
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from font_support import prepare_font
    root, destination = Path(root).resolve(), Path(destination).absolute()
    manifest = json.loads((root / 'fonts/manifest.json').read_text())
    defaults = [f for f in manifest['fonts'] if f.get('defaultInstall') is True]
    if {f['id'] for f in defaults} != {'noto-sans-sc-regular', 'dejavu-sans-regular'} or len(defaults) != 2:
        raise ValueError('Full installation defaults must be exactly the Chinese and English basic families')
    entries = {f['id']: prepare_font(f, destination / 'fonts/defaults', cache_root, root) for f in defaults}
    result = {'schemaVersion': 1, 'directory': str(destination / 'fonts/defaults'), 'entries': entries}
    (destination / 'fonts/ready.json').write_text(json.dumps(result, indent=2) + '\n')
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__); parser.add_argument('command', choices=['prepare-fonts'])
    parser.add_argument('--root', required=True); parser.add_argument('--to', required=True); parser.add_argument('--cache-root', required=True)
    args = parser.parse_args()
    try:
        result = prepare_default_fonts(Path(args.root), Path(args.to), Path(args.cache_root)); print(json.dumps(result)); return 0
    except KeyboardInterrupt:
        print(json.dumps({'status': 'failed', 'error': {'code': 'FONT_CANCELLED', 'message': 'Font step cancelled'}})); return 1
    except Exception as error:
        print(json.dumps({'status': 'failed', 'error': {'code': 'FONT_PREPARE_FAILED', 'message': str(error)}})); return 1
if __name__ == '__main__': sys.exit(main())
