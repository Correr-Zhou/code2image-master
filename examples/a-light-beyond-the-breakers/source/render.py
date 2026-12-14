"""Native raster engraving of a coastal beacon through a night squall."""

import argparse, json
from pathlib import Path
import numpy as np
from PIL import Image
from geometry import Camera, unit, poly, line, cubic
from beacon import headland, lighthouse
from sea import sea_ridge, main_sea, ribbon
from weather import atmosphere, binary


def foreground(im, W, rng):
    # Broken, low whaleback ledges anchor the observer on a wet foreshore.
    points = [
        (0.68, 0.59),
        (0.713, 0.562),
        (0.751, 0.559),
        (0.776, 0.551),
        (0.80, 0.55),
        (0.819, 0.542),
        (0.846, 0.537),
        (0.862, 0.533),
        (0.887, 0.534),
        (0.905, 0.522),
        (0.934, 0.519),
        (0.955, 0.51),
        (0.977, 0.511),
        (1.03, 0.49),
        (1.05, 0.64),
    ]
    poly(im, points, 6, W)
    for a, b in zip(points[1:-2], points[2:-1]):
        a = np.array(a)
        b = np.array(b)
        dist = np.linalg.norm(b - a)
        chunk = np.array([a, b, b + [-0.009, 0.007], a + [-0.005, 0.003]])
        poly(im, chunk, rng.integers(23, 67), W)
        if rng.random() < 0.63:
            line(im, [a, a + 0.68 * (b - a)], rng.integers(74, 152), W)
    for i in range(76):
        x = rng.uniform(0.61, 1.02)
        y = 0.566 - (x - 0.70) * 0.12 + rng.normal(0, 0.008)
        k = rng.uniform(0.001, 0.024)
        f = rng.uniform(0.0006, 0.0022)
        q = cubic([x, y], [[x + 0.3 * k, y - 0.001, x + 0.8 * k, y - 0.0015, x + k, y]])
        ribbon(
            im, q, f * np.sin(np.linspace(0, np.pi, len(q))), rng.integers(37, 128), W
        )


def draw(cfg):
    W = cfg['logical_width']
    camera = Camera(cfg['camera'])
    rng = np.random.default_rng(cfg['seed'])
    lamp = np.array(cfg['lamp'])
    aim = unit(np.array(cfg['beam_direction']))
    base = camera.project([lamp[0], 3, lamp[2]])
    im = atmosphere(camera, lamp, aim, W, cfg, rng)
    hor = camera.project([0, 0, 9000])[1]
    poly(im, [(-1, hor), (2, hor), (2, 1.5), (-1, 1.5)], 49, W)
    sea_ridge(im, camera, cfg['other_ridges'][0], W, 0, rng, True)
    headland(im, camera, base, W, rng)
    lighthouse(im, camera.project(lamp), base, W, rng)
    for i in [1, 2]:
        sea_ridge(im, camera, cfg['other_ridges'][i], W, i, rng, True)
    main_sea(im, camera, cfg['main_breaker'], W, rng, True)
    sea_ridge(im, camera, cfg['other_ridges'][3], W, 3, rng, True)
    foreground(im, W, rng)
    return binary(im, cfg).resize(tuple(cfg['output_size']), Image.Resampling.NEAREST)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument(
        '--parameters', default=str(Path(__file__).with_name('parameters.json'))
    )
    ap.add_argument('--output', default='final.png')
    args = ap.parse_args()
    cfg = json.loads(Path(args.parameters).read_text())
    draw(cfg).save(args.output, bits=1, compress_level=9)
