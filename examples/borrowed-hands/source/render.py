"""Render 借来的手 on its panoramic sheet. Usage: python render.py --output final.png"""

import argparse
from pencil import *
from gallery import wall, display_cabinet, table, studio_stool, cast_shadow
from figures import figure, gripping_fingers
from specimen import cetacean, loose_bone
import drawing


class PlacedView:
    """Project a group about a model landmark placed on the drawing sheet."""
    def __init__(self, view, landmark, position, scale=1):
        self.view = view
        self.origin = view(landmark)
        self.position = np.asarray(position, float)
        self.scale = scale

    def __call__(self, p):
        return self.position + (self.view(p) - self.origin) * self.scale


def blocks():
    p = []
    for who in ["giver", "receiver"]:
        hip, r, legs, arms = pose(None, who)
        p.append(
            [hip + [-20, 0, 0], hip + [20, 0, 0], r + [22, -45, 0], r + [-14, 0, 0]]
        )
        for ch in [*legs, *arms]:
            for a, b in zip(ch, ch[1:]):
                p.append(
                    [a + [-10, 0, 0], a + [10, 0, 0], b + [6, 0, 0], b + [-6, 0, 0]]
                )
    p.append([(434, 682, -39), (600, 682, -39), (600, 682, 56), (434, 682, 56)])
    for x, s in [(449, -1), (581, 1)]:
        for z in [-25, 44]:
            p.append(
                [
                    (x - 4, 687, z),
                    (x + 4, 687, z),
                    (x + s * 20 + 4, 847, z + 6),
                    (x + s * 20 - 4, 847, z + 6),
                ]
            )
    return p


def render(settings, out):
    width = settings["width"]
    height = settings["height"]
    if width <= 0 or height <= 0 or width * 9 != height * 16:
        raise ValueError("The panoramic composition requires a positive 16:9 picture area.")
    drawing.LIGHT = np.array(settings["light_position"], float)
    view = View(-21, 9, 0.99, 195, -1)
    g = Pencil(view, height / 900, settings, True)
    foreground = PlacedView(view, [641, 445, 18], settings["handoff_at_bone"], 1.15)
    wall(g)
    g.view = foreground
    cast_shadow(g, blocks())
    g.view = PlacedView(view, [-90, 666, -192], settings["cabinet_front_left"])
    display_cabinet(g)
    g.view = PlacedView(view, [976, 710, -52], settings["cart_top_front"])
    table(g)
    g.view = PlacedView(view, spine(0), settings["mount_at_neck"], settings["mount_scale"])
    cetacean(g, settings["mount_scale"])
    g.view = foreground
    studio_stool(g)
    figure(g, "receiver")
    figure(g, "giver")
    loose_bone(g)
    gripping_fingers(g)
    g.finish(out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--params", type=Path, default=D / "parameters.json")
    ap.add_argument("--output", type=Path, default=Path("final.png"))
    ap.add_argument("--width", type=int)
    args = ap.parse_args()
    p = json.loads(args.params.read_text())
    if args.width is not None:
        p.update(width=args.width, height=9 * args.width // 16)
    render(p, args.output)
