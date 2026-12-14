"""Compose the four spot inks as editable native vector groups."""

from model import *
from figure import figure
from umbrellas import canopy, screens
from street import road, water, rain, polygon_mark


def paper_tooth(seed):
    rng = random.Random(seed + 130)
    marks = []
    for _ in range(360):
        q = (rng.uniform(0, 189), rng.uniform(0, 201))
        marks.append(
            polygon_mark(
                q, (rng.uniform(0.53, 2.45), rng.uniform(-0.88, 0.81)), rng.uniform(0.30, 0.88)
            )
        )
    return (
        '<defs><pattern id="paper-grain" width="189" height="201" patternUnits="userSpaceOnUse">'
        + path(" ".join(marks), "p")
        + '</pattern></defs><path d="M0 0H1280V720H0Z" fill="url(#paper-grain)"/>'
    )


def assembled(params):
    PALETTE.update(params["inks"])
    C = Cam(**params["camera"])
    ps = [Person(d) for d in params["people"]]
    seed = params["seed"]
    st = params["street"]
    sky = norm(params["sky_direction"])
    art = [screens(), road(C, st, seed), rain(C, st, seed), water(C, ps, seed)]
    for p in sorted(ps, key=lambda p: C.depth(p.pole(p.poleHeight * 0.66))):
        art.append(group(p.id, figure(p, C) + canopy(p, C, sky, seed)))
    art.append(group("paper-reserves", paper_tooth(seed)))
    from xml.sax.saxutils import escape

    title = escape(params["title"])
    w, h = params["canvas"]
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 1280 720"><title>{title}</title>\n'
        + "\n".join(art)
        + "</svg>\n"
    )


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Editable SVG output")
    parser.add_argument("--params", type=Path, default=Path(__file__).with_name("parameters.json"))
    args = parser.parse_args()
    args.output.write_text(assembled(json.loads(args.params.read_text())))
