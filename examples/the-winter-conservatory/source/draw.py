"""Draw the editable vector plate, then take a paper impression at publication size."""

import argparse, subprocess, tempfile
from geometry import BASE, Plate
import glasshouse as house
import plants
import environment as env


def draw(detail=True):
    d = Plate(detail)
    if detail:
        env.winter_wood(d)
        env.glass_marks(d)
    house.far_wall(d)
    house.floor(d)
    house.ribs(d)
    house.bed_walls(d)
    plants.plant_beds(d, False)
    house.screen(d)
    plants.plant_beds(d, True)
    plants.palm(d)
    plants.trunk_toe(d)
    plants.plant_beds(d, True, True)
    return d


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--svg", type=str)
    p.add_argument("--output", default="final.png")
    p.add_argument("--construction", action="store_true")
    a = p.parse_args()
    from pathlib import Path

    with tempfile.TemporaryDirectory() as td:
        svg = Path(a.svg) if a.svg else Path(td) / "plate.svg"
        draw(not a.construction).write(svg)
        subprocess.run(
            [
                "node",
                str(BASE / "raster.cjs"),
                str(svg),
                a.output,
                "1000" if a.construction else "2560",
            ],
            check=True,
        )
        if not a.construction:
            from impression import impress

            impress(a.output)
