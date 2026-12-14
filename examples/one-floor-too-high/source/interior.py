"""Stairwell in metres. Window, doors and floor details use projected local planes."""

from drawing import *
from characters import pose

pal = P["palette"]


class Stairwell(Room):
    def vertical(self, x, y, z, unit=0.01):
        return self.plane((x, y, z), (unit, 0, 0), (0, 0, -unit))

    def actor(self, who, draw):
        x, y, z = getattr(self, who)
        X, Y = self.p(x, y, z)
        sc = self.scale * 0.01
        # Project the shoe upper along the light ray to its support plane.
        ray = P["sun_ray"]
        for chain in pose[who][:2]:
            ax, _ = chain[-1]
            c = (
                x + ax * 0.01 / self.ct + 0.055 * ray[0],
                y + 0.055 * ray[1],
                z + 0.001,
            )
            self.projpoly(
                [
                    (
                        c[0] + 0.14 * cos(pi * t / 12),
                        c[1] + 0.062 * sin(pi * t / 12),
                        c[2],
                    )
                    for t in range(24)
                ],
                "#b79c7b",
                "none",
            )
        grp(who, f"translate({fmt(X)} {fmt(Y)}) scale({fmt(sc)} {fmt(sc*self.ce)})")
        draw(who)
        end()

    def render(self, file, actor):
        start()
        self.backdrop()
        self.lower_floor()
        self.steps()
        self.actor("resident", actor)
        self.actor("courier", actor)
        self.rail()
        save(file)
