"""Rebuild the pin list and winding from the editable bridge and water generator."""
import argparse
import json
from pathlib import Path
from bridge import build, WORLD


def build_winding():
    root = Path(__file__).resolve().parent
    parameters = json.loads((root / 'scene.json').read_text())
    WORLD.update(parameters['masonry'])
    return build(parameters['camera'], stage=parameters['drawing_stage'])


if __name__ == '__main__':
    cli = argparse.ArgumentParser()
    cli.add_argument('--output', default='winding.json')
    args = cli.parse_args()
    winding = build_winding()
    Path(args.output).write_text(json.dumps(winding, separators=(',', ':')) + '\n')
