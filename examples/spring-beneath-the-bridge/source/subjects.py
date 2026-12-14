"""Birds, the attached mud cup, and the shallow slot behind its lip."""

import pen
from pen import n, xy, tint, rng


def swallow(g, x, y, size, rotation, phase, formal=True):
    dark = pen.ink
    base = pen.paper
    g.group(
        attrs=f'transform="translate({xy((x,y))}) scale(-1 1) rotate({rotation}) scale({size})"'
    )
    # Opposing banks expose the far wing and the underside of the near wing.
    if phase == 0:
        far = "M-5 -4 Q-21 -15 -30 -32 Q-38 -44 -39 -57 Q-28 -43 -19 -36 C-7 -27 2 -17 6 -5Z"
        near = "M-6 -1 C-14 6 -19 18 -30 28 C-40 36 -52 43 -63 47 Q-49 45 -41 42 L-45 46 Q-29 41 -18 34 Q-3 26 4 13 Q10 6 6 1Z"
    else:
        far = "M-9 -4 C-15 -15 -15 -25 -13 -35 Q-10 -46 -12 -58 Q-5 -45 -4 -36 Q1 -21 5 -5Z"
        near = "M-7 1 Q-22 -5 -33 -14 Q-43 -21 -60 -39 Q-57 -26 -48 -16 Q-52 -18 -56 -23 Q-45 -8 -28 1 Q-12 12 1 9 L7 2Z"
    g.path(far, tint(0.65), dark, 1)
    g.path(
        "M-13 1 Q-27 1 -36 -3 Q-49 -9 -64 -15 Q-56 -7 -43 -.5 Q-34 4 -27 6 Q-40 10 -54 13 Q-63 15 -70 18 Q-50 17 -32 13 Q-20 11 -12 8Z",
        dark,
        dark,
        1,
    )
    g.path(
        "M-24 4 C-15 2 -8 -4 1 -5 Q6 -7 11 -6 Q17 -15 25 -12 Q30 -11 31 -6 L39 -4 L32 -2 Q31 4 23 6 Q16 14 3 15 Q-11 15 -24 6Z",
        base,
        dark,
        1.55,
    )
    g.path(
        "M-24 4 C-12 1 -7 -5 2 -5 Q8 -7 11 -6 Q16 -15 25 -12 Q29 -11 31 -6 L39 -4 L30 -3 Q26 -6 23 -4 Q18 -2 17 0 Q9 -1 4 1 Q-7 5 -19 8Z",
        dark,
        "none",
    )
    g.path(
        "M18 -1 Q23 -6 28 -4 L32 -3 Q31 2 26 4 Q20 6 18 4 L15 3Z", tint(0.40), "none"
    )
    g.path("M9 2 Q13 4 16 3 Q20 7 25 6 Q19 12 14 12 Q14 8 9 6Z", dark, "none")
    g.path(near, tint(0.89), dark, 1.1)
    g.ellipse(26, -7.1, 1.45, 1.48, dark, base, 0.65)
    g.ellipse(26.4, -7.6, 0.5, 0.5, base)
    if formal:
        if phase == 0:
            for j in range(6):
                g.path(
                    f"M{1-j*.6} {6+j*.5} Q{-10-j*2} {21+j*2} {-27-j*5.3} {32+j*2.55}",
                    "none",
                    tint(0.26 + j * 0.044),
                    0.62,
                )
            for j in range(5):
                g.path(
                    f"M{-4-j*.8} {-7-j*.2} Q{-22-j} {-22-j*3} {-27-j*2} {-34-j*3.8}",
                    "none",
                    tint(0.31),
                    0.58,
                )
        else:
            for j in range(6):
                g.path(
                    f"M{-6+j*.7} {3+j*.62} Q{-24-j} {-1-j*1.3} {-36-j*4} {-8-j*4.9}",
                    "none",
                    tint(0.32 + j * 0.055),
                    0.65,
                )
            for j in range(4):
                g.path(
                    f"M{-1-j*1.5} -7 Q-10 -20 {-8-j*.9} {-35-j*4.3}",
                    "none",
                    tint(0.28),
                    0.6,
                )
        for j in range(3):
            g.path(
                f"M{-19+j*3} {4+j*1.8} Q-32 {5+j} {-49-j*3} {12+j}",
                "none",
                tint(0.38),
                0.65,
            )
        for j in range(16):
            xx = rng.uniform(-12, 12)
            yy = rng.uniform(6, 11)
            g.path(f"M{xx} {yy} q1.6 .2 2.6 -1", "none", tint(0.34), 0.65)
        # Two tucked toes, scarcely breaking the warm belly.
        g.path("M-8 11.8 q-3 2.8 -6 3 m4 -1.6 -3 -.1", "none", dark, 0.9)
    g.path(
        "M36 -5 Q36 -8 39 -7.3 Q41 -10.3 43 -7.8 Q47 -8.2 47.3 -5 Q50 -3 47.5 -.8 Q45.8 1.7 43.1 1 Q40.7 2.1 38.3 -.7 Q35 -.6 36 -5Z",
        pen.clay,
        dark,
        1.0,
    )
    if formal:
        g.path(
            "M37.6 -4.4 q1.5 -3 3 -1 m1.7 -1.7 1.8 .3 m-1.4 3.8 q2.5 -1.7 4.2 -.8",
            "none",
            tint(0.21),
            0.72,
        )
        g.path("M39.1 -.1 l1.6 1.2 2.4 -.8 m1.8 -4.4 1.5 -.5", "none", dark, 0.72)
    g.end()


def nesting(sc, formal):
    p, g = sc.p, sc.g
    cx, cy = p(4.2, 4.85, 6.18)
    g.group("nest-and-emerging-swallow", f'transform="translate({xy((cx,cy))})"')
    mud = tint(0.28)
    dark = pen.ink
    P = pen.paper
    bowl = "M-29 -2 Q-23 -3 -18 -5 L38 -13 Q44 -15 45 -9 L41 -1 Q43 4 37 13 Q37 21 31 23 Q23 32 15 32 Q7 35 1 31 Q-9 31 -16 25 Q-24 22 -24 16 Q-31 11 -29 -2Z"
    g.path(bowl, mud, dark, 1.5)
    g.path("M-32 -.5 Q-18 -8 5 -10 L40 -13 L42 -9 Q21 .5 3 6 L-24 12Z", dark, "none")
    # The back half of this body is covered by the following near lip.
    g.path(
        "M18 -4 C5 -4 -6 1 -17 3 Q-26 3 -32 8 Q-41 6 -47 13 L-48 16 L-58 21 L-47 19 Q-47 23 -42 25 Q-34 29 -26 24 Q-18 20 -12 19 Q-2 15 11 7Z",
        P,
        dark,
        1.55,
    )
    g.path(
        "M10 -3 Q-6 0 -17 3 Q-26 3 -32 8 Q-41 6 -47 13 L-48 16 L-58 21 L-45 17 Q-39 15 -35 17 Q-27 12 -20 12 Q-9 7 4 6Z",
        tint(0.83),
        dark,
        0.8,
    )
    g.path(
        "M-32 11 Q-23 10 -16 16 Q-10 22 -7 29 Q-3 40 6 48 Q-6 45 -14 38 L-12 42 Q-24 32 -29 25 Q-36 15 -32 11Z",
        dark,
        dark,
        0.8,
    )
    g.ellipse(-43, 13.5, 1.55, 1.6, dark, P, 0.7)
    # Mud fillets interrupt both back contours. A narrow light rim turns over the cup.
    lip = "M-18 7 Q-11 6 -7 3.1 Q-1 3 2 .8 Q8 1 12 -2 Q15 -3 19 -2.6 Q25 -5 28 -6.2 Q34 -6 41 -10 L39 -4 Q36 0 37 6 Q37 17 28 23 Q15 32 3 27 Q-8 22 -13 16Z"
    g.path(lip, mud, dark, 1.4)
    g.path(
        "M-18 7 Q-12 7 -7 3.1 Q-2 3 2 .8 Q7.5 1 12 -2 Q16 -3 19 -2.6 Q25 -5 28 -6.2 Q34 -6 41 -10 L38 -6.4 Q14 2.4 9 3 Q-2 5 -12 10Z",
        tint(0.065),
        dark,
        0.75,
    )
    if formal:
        # Packed mud is laid in courses. Shared, discontinuous crevices replace
        # separate outlined units, so adjoining lumps remain one load-bearing mass.
        g.clip(lip)
        g.path(
            "M-20 7 Q-10 16 -4 18 Q3 23 13 22 Q28 23 42 8 L44 31 L16 43 L-12 35Z",
            tint(0.57),
            "none",
        )
        for row in range(5):
            yy = 9 + row * 5.1
            x = -18 + rng.uniform(-3, 3)
            while x < 44:
                width = rng.uniform(5, 12)
                y = yy - x * 0.228 + rng.uniform(-2, 1.8)
                g.path(
                    f"M{n(x)} {n(y)}q{n(width*.23)} .7 {n(width*.43)} 2.0 q{n(width*.25)} .8 {n(width*.57)} -1.4 q{n(-width*.20)} 2.1 {n(-width*.42)} 2.3 q{n(-width*.32)} .1 {n(-width*.58)} -2.9Z",
                    tint(rng.uniform(0.53, 0.82)),
                    "none",
                )
                if rng.random() < 0.68:
                    g.path(
                        f"M{n(x+1)} {n(y-1.2)} q{n(width*.21)} -1.7 {n(width*.48)} -1.8",
                        "none",
                        tint(rng.uniform(0.07, 0.20)),
                        rng.uniform(0.58, 1.45),
                    )
                for i in range(rng.randint(2, 5)):
                    xx = x + rng.uniform(0, width)
                    v = y + rng.uniform(-2, 2.2)
                    g.path(
                        f"M{n(xx)} {n(v)}l{n(rng.uniform(.22,1.75))} {n(rng.uniform(-1.1,.15))}",
                        "none",
                        tint(rng.uniform(0.42, 0.74)),
                        rng.uniform(0.40, 0.93),
                    )
                x += width * 0.92
        g.end()
        for xx, yy, endx, endy in [
            (7, 22, 31, 34),
            (-1, 25, -13, 37),
            (17, 27, 47, 18),
            (26, 20, 45, 11),
            (8, 30, 22, 38),
        ]:
            g.path(f"M{xx} {yy} Q{xx+9} {yy+2} {endx} {endy}", "none", dark, 0.7)
        for j in range(5):
            g.path(
                f"M{-29+j*.7} {15+j*.7} Q-24 28 {-12+j*3.4} {35+j*2.4}",
                "none",
                tint(0.35),
                0.65,
            )
        g.path("M-43 20 q3 -2 5 -2 m1 .3 4 -1.5 m-6 6 5 -1.2", "none", tint(0.47), 0.8)
    g.end()


def birds(sc, formal=True):
    nesting(sc, formal)
    sc.g.group("returning-swallows")
    for pose, s, y, z, size, angle in [
        (0, 7.85, 2.35, -0.32, 1.12, -28),
        (1, 10.1, 1.77, -0.53, 0.87, -10),
    ]:
        swallow(sc.g, *sc.p(s, y, z), size, angle, pose, formal)
    sc.g.end()
