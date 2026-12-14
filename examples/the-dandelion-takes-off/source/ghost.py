"""Hand-shaped cel contours, expression and the hand wrapped around the stem."""

from geometry import *


def clipped(d, color, clip="ghost-volume"):
    return path(d, color, extra=f'clip-path="url(#{clip})"')


def terminal_plane(sun):
    # The visible intersection of a unit sphere and the source's horizon plane.
    dx, dy, dz = sun
    planar = math.hypot(dx, dy)
    ux, uy = dx / planar, dy / planar
    front = dz / math.sqrt(dx * dx + dy * dy + dz * dz)
    points = []
    for i in range(65):
        t = -1 + i / 32
        q = -front * sqrt(max(0, 1 - t * t))
        points.append((398 + 80 * (-uy * t + ux * q), 300 + 80 * (ux * t + uy * q)))
    return points


def ghost_body(c, sun):
    d = "M328 271 C342 240 372 222 410 226 C437 228 458 241 468 260 C484 286 483 315 470 338 C455 363 428 379 395 381 C369 383 350 374 329 367 C309 360 299 366 288 369 C278 373 269 372 269 367 Q269 362 277 355 C257 362 239 365 223 360 C213 357 209 351 220 349 C244 345 256 334 270 324 C293 309 313 310 328 271Z"
    q = [
        '<defs><clipPath id="ghost-volume">' + path(d, "white") + "</clipPath></defs>",
        path(d, P["body"]),
    ]
    # Map the light-plane guide to the squash of the lower cheek. The hem has its own folded receiver.
    points = terminal_plane(sun)
    from_light = (-sun[0] * 260, -sun[1] * 260)
    far = [
        (points[-1][0] + from_light[0], points[-1][1] + from_light[1]),
        (points[0][0] + from_light[0], points[0][1] + from_light[1]),
    ]
    q.append(clipped("M" + " L".join(pp(p) for p in points + far) + "Z", P["shade"]))
    q.append(
        clipped(
            "M205 348 C248 354 275 322 298 325 C316 326 335 346 359 348 Q386 358 421 350 L449 403H203Z",
            P["shade"],
        )
    )
    q.append(
        clipped(
            "M210 349 C236 356 254 347 267 341 C284 333 299 333 316 344 C301 339 288 345 272 352 C247 365 227 364 210 357Z",
            "#aaa7ce",
        )
    )
    q.append(
        clipped(
            "M279 367 C294 364 307 349 326 353 Q339 356 353 363 Q340 359 327 359 Q309 358 292 371Z",
            "#b2a8cd",
        )
    )
    q.append(
        clipped(
            "M326 371 Q343 359 365 365 C395 377 425 370 443 359 Q419 384 386 383Z",
            P["edge"],
        )
    )
    q.append(
        clipped(
            "M338 271 C349 244 368 234 387 233 C394 233 394 235 387 238 C365 244 350 256 343 271 Q337 285 333 287 Q332 284 338 271Z",
            "#fffdf0",
        )
    )
    q.append(clipped("M390 231 Q399 229 404 232 Q401 235 393 234Z", "#fffdf0"))
    q.append(
        clipped(
            "M270 327 Q292 311 304 311 Q293 313 284 324 Q278 329 270 330Z", "#fffae7"
        )
    )
    q.append(path(d, "none", P["ink"], 3))
    q.append(path("M227 360 Q243 364 264 358 Q250 365 233 363Z", "#42364e"))
    q.append(path("M354 375 Q385 386 415 376 Q398 385 378 382Z", "#42364e"))
    return group("cream-ghost", q, c.plane(28))


def back_flipper(c):
    d = "M337 313 C317 310 308 306 296 295 C287 290 274 294 268 290 C264 287 266 282 270 281 Q263 277 267 274 Q272 270 279 274 Q276 268 282 269 C295 270 302 281 313 283 Q325 289 339 287"
    q = [
        path(d, P["shade"], P["ink"], 2.8),
        path(
            "M275 286 Q290 286 303 294 C313 302 323 305 332 302 Q325 312 319 310 Q307 306 296 298 Q288 292 275 290Z",
            "#ada9cc",
        ),
        path("M272 275 Q278 272 286 279", "none", "#ebe2eb", 1.8),
    ]
    return group("trailing-mitten", q, c.plane(13))


def reaction(c):
    ink = P["ink"]
    l = []
    # Two accents travel across the head at different heights. One brow is still relaxed.
    l.append(
        path(
            "M356 281 C363 272 372 268 381 274 Q373 273 368 276 Q361 281 358 282Z",
            ink,
            ink,
            1,
        )
    )
    l.append(
        path(
            "M411 261 C418 249 429 247 436 252 Q431 252 425 254 Q417 256 412 262Z",
            ink,
            ink,
            0.8,
        )
    )
    l.append(
        path(
            "M364 289 Q377 279 393 282 Q390 296 377 298 Q368 299 364 289Z",
            "#fffdf2",
            ink,
            2.6,
        )
    )
    l.append(path("M363 290 Q373 279 391 280 Q394 280 395 282 Q380 282 366 292Z", ink))
    l.append(ellipse(384.5, 287.6, 4.8, 7.5, ink, rot=27))
    l.append(ellipse(385.7, 289.3, 2.3, 3.4, "#705676", rot=27))
    l.append(ellipse(386.4, 284.0, 1.8, 1.5, "#fffbdf"))
    l.append(ellipse(428.4, 277.9, 13.6, 16.7, "#fffcf0", ink, 3.0, rot=15))
    l.append(path("M416 269 Q425 254 438 263 Q432 258 425 261 Q420 264 416 269Z", ink))
    l.append(ellipse(434.7, 273.6, 5.8, 7.5, ink, rot=19))
    l.append(ellipse(435.7, 276, 2.9, 3.4, "#69516f", rot=19))
    l.append(ellipse(436.7, 270.5, 2.1, 1.8, "#fff8df"))
    mouth = "M389 307 Q396 310 400 307 C405 300 411 302 414 309 C418 317 415 325 409 327 C403 329 399 323 398 317 Q395 312 390 310Z"
    l.append(path(mouth, "#5c3c53", ink, 2.1))
    l.append(path("M401 308 Q405 304 408 305 Q406 308 402 310Z", "#fff4db"))
    l.append(
        path(
            "M402 321 C405 318 410 316 414 318 Q414 323 409 325 Q405 327 402 321Z",
            "#ee9797",
        )
    )
    for x, y, rx in [(357.5, 306.5, 10), (447, 295.3, 7.8)]:
        l.append(ellipse(x, y, rx, 3.9, "#efa9ac", rot=-16))
        for i in range(3):
            xx = x - 4 + i * 3.3
            yy = y + 1 - i * 0.3
            l.append(path(f"M{xx+1.2} {yy-2.1} l-2.2 3.9", "none", "#d98294", 1.05))
    l.append(path("M401 330 Q406 333 410 330", "none", "#ce92a4", 1.15))
    return group("face", l, c.plane(34))


def grasp(c, grip):
    ax, ay = c.at(449, 331, 36)
    hx, hy = c.at(*grip)
    s = c.s
    x, y = (ax - hx) / s, (ay - hy) / s
    d = f"M{x-2:.2f} {y-14:.2f} C{x+12:.2f} {y-18:.2f} -23 19 -15 8 Q-15 1 -12 -6 Q-10 -11 -7 -9 Q-4 -8 -5 -3 Q0 -11 6 -10 Q11 -10 11 -6 Q16 -6 15 -2 Q15 2 11 4 Q11 8 5 10 Q-1 12 -4 14 C-14 24 -24 48 -45 62 Q{x+6:.2f} {y+9:.2f} {x-4:.2f} {y+6:.2f}"
    q = [
        '<defs><clipPath id="forelimb">' + path(d, "white") + "</clipPath></defs>",
        path(d, P["body"], P["ink"], 3.2),
    ]
    q.append(
        clipped(
            "M-76 83 Q-53 66 -41 54 C-18 31 -17 18 -4 11 Q4 8 10 3 Q13 1 18 -2 L27 44 L-54 91Z",
            P["shade"],
            "forelimb",
        )
    )
    q.append(
        clipped(
            "M-15 14 Q-9 13 -3 8 Q3 5 10 4 Q7 10 -2 13 Q-8 16 -13 19Z",
            "#e2c6cf",
            "forelimb",
        )
    )
    q.append(path(d, "none", P["ink"], 2.65))
    q.append(
        path(
            "M-5 -3 C-1 -5 4 -8 8 -7 M-1 2 Q5 -3 11 -3 M1 6 Q7 2 11 2",
            "none",
            P["ink"],
            1.65,
        )
    )
    q.append(path("M-14 7 Q-14 -1 -11 -5", "none", "#fffbed", 1.7))
    return group("weight-bearing-hand", q, f"translate({N(hx)} {N(hy)}) scale({s})")
