"""Rebuild the native shapes and render them to an indexed PNG."""

import argparse
import json
import subprocess
import tempfile
from pathlib import Path
from painting import assembled


def main():
    source = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--params", type=Path, default=source / "parameters.json")
    parser.add_argument(
        "--svg", type=Path, help="Also save regenerated editable vector artwork here."
    )
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        svg = args.svg or Path(folder) / "print.svg"
        svg.write_text(assembled(json.loads(args.params.read_text())))
        subprocess.run(
            ["node", str(source / "raster.cjs"), str(svg), str(args.output), str(args.params)],
            check=True,
        )


if __name__ == "__main__":
    main()
