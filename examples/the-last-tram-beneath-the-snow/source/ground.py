from pixels import *
from setting import atmosphere


def base(c):
    atmosphere(c)
    yy, xx = c.grid
    rays = (
        c.forward
        + (xx[:, :, None] - W / 2) / c.f * c.right
        - (yy[:, :, None] - H / 2) / c.f * c.up
    )
    t = -c.pos[1] / np.where(abs(rays[:, :, 1]) < 0.000001, 0.000001, rays[:, :, 1])
    X = c.pos[0] + t * rays[:, :, 0]
    Z = c.pos[2] + t * rays[:, :, 2]
    g = (t > 0) & (t < 235)

    def paint(mask, color):
        c.inner[g & mask] = idx[color]

    paint(g, "snow")
    paint(t > 74, "haze")
    paint(t > 145, "far")
    # Closed access apron behind the tram opens onto a group of far turnouts.
    for z in [-30, -22, -14, 0, 6, 13]:
        a = abs(Z - z)
        quiet = z < -5
        paint(a < 1.36, "haze" if quiet else "bank")
        paint(
            (a < 1.3) & (abs((X + 0.4) % 1.12 - 0.56) < 0.11) & (t < 48),
            "bank" if quiet else "steel",
        )
    T = np.clip((X + 18) / 44, 0, 1)
    branch = 6 - 6 * T * T * (3 - 2 * T)
    paint(abs(Z - branch) < 1.27, "bank")
    paint(
        (abs(Z - branch) < 1.23) & (abs((X + 0.4) % 1.12 - 0.56) < 0.10) & (t < 42),
        "steel",
    )
    # Nose lamp and sill source directed slightly toward the viewer, so light reaches visible snow.
    lamp = (-5.54, 1.10, 0.89)
    distance = lamp[0] - X
    axis = lamp[2] + 0.07 * distance
    offset = Z - axis
    outer = (
        (distance >= -0.2) & (distance < 5.4) & (abs(offset) < 0.29 + 0.13 * distance)
    )
    # The distal light catches two isolated windward snow crests within the lamp fan.
    fan = (distance > 4) & (distance < 7.7) & (abs(offset) < 0.21 + 0.12 * distance)
    middle = abs((distance - 5.10) / 1.31) + abs((offset + 0.02) / 0.62) < 1.15
    tip = abs((distance - 6.43) / 0.88) + abs((offset - 0.26) / 0.37) < 1.02
    paint(fan & (middle | tip), "rose")
    inner = (
        (distance >= -0.2) & (distance < 4.1) & (abs(Z - axis) < 0.23 + 0.10 * distance)
    )
    paint(outer & (distance < 4.4 + 0.48 * np.cos(offset * 4 + 2.9)), "muted")
    paint(inner & (distance < 3.5 + 0.22 * np.sin(offset * 5)), "stripe")
    sh = Image.new("1", (W, H))
    dr = ImageDraw.Draw(sh)
    dr.polygon(
        [
            tuple(c.proj(q)[:2])
            for q in [(-5.5, 0, -1.2), (5.6, 0, -1.2), (5.8, 0, 1.33), (-5.4, 0, 1.33)]
        ],
        fill=1,
    )
    paint(np.asarray(sh), "wood")
    for z in [-30, -22, -14, 0, 6, 13, "branch"]:
        for rail in [-0.78, 0.78]:
            pts = []
            for x in np.arange(-38, 110, 0.75):
                u = np.clip((x + 18) / 44, 0, 1)
                mid = 6 - 6 * u * u * (3 - 2 * u) if z == "branch" else z
                if c.proj((x, 0.03, mid + rail))[2] > 0:
                    pts.append((x, 0.03, mid + rail))
            c.line(pts, "steel" if z in [-30, -22, -14] else "wood", 1)
            if z == 0:
                pts = [(x, 0.085, zz) for x, y, zz in pts]
                c.line(pts, "steel", 1, 0.00011)
                if rail > 0:
                    c.line(
                        [(lamp[0] - 3.2, 0.09, 0.78), (lamp[0] - 0.1, 0.09, 0.78)],
                        "stripe",
                        1,
                        0.00015,
                    )
