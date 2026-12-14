"""Draw The Open Interval as native rectangles, then export the same geometry."""
import argparse
import json
from pathlib import Path
from xml.etree import ElementTree as ET

from PIL import Image, ImageDraw, PngImagePlugin

WIDTH, HEIGHT = 2560, 1440
SCALE = WIDTH / 960
TITLE = "The Open Interval"
ARTIST_DIR = Path(__file__).resolve().parent


def compose(params):
    """Coordinates are edges in the 960 × 540 design space, measured from upper left."""
    red_left, red_right = 61, params['red_right']
    blue_left, blue_right = 27, 174
    red_foot, tongue_end = 201, 241
    inlet_bottom = tongue_end + params['entry_height']
    floor = 399
    drop_x, drop_base = params['yellow_left'], params['yellow_base']
    yellow_top = drop_base - 76
    if not (110 <= red_right <= 350 and 8 <= params['entry_height'] <= 45):
        raise ValueError('Use red_right in 110..350 and entry_height in 8..45.')
    if not (650 <= drop_x <= 785 and 284 <= drop_base <= 348):
        raise ValueError('Use yellow_left in 650..785 and yellow_base in 284..348.')
    if not (drop_x + 20 <= params['floor_end'] <= 920):
        raise ValueError('Place floor_end at least 20 units past yellow_left and at or before 920.')

    # Plane and bar neighbors share their boundary coordinates.
    return {
        'ground': [
            ('field', 'white', 0, 0, 960, 540),
        ],
        'color-planes': [
            ('yellow-register', 'yellow', 0, 0, red_left-12, 24),
            ('red-bay', 'red', red_left, 32, red_right, red_foot),
            ('blue-bay', 'blue', blue_left, inlet_bottom+14, blue_right, floor),
            ('yellow-bay', 'yellow', drop_x, yellow_top, 960, drop_base-10),
        ],
        'upper-left-divisions': [
            ('cap', 'ink', 0, 24, red_right+11, 32),
            ('left-jamb', 'ink', red_left-12, 0, red_left, tongue_end),
            ('right-jamb', 'ink', red_right, 0, red_right+11, red_foot+10),
            ('upper-lip', 'ink', 0, red_foot, 412, red_foot+10),
            ('outside-cheek', 'ink', 0, red_foot+10, 20, tongue_end),
            ('short-tongue', 'ink', 0, tongue_end-6, 115, tongue_end),
        ],
        'lower-left-divisions': [
            ('lower-lip', 'ink', 0, inlet_bottom, 347, inlet_bottom+14),
            ('blue-left-jamb', 'ink', blue_left-8, inlet_bottom+14, blue_left, 540),
            ('cropped-heel', 'ink', 0, floor+10, blue_left, 540),
            ('under-blue', 'ink', blue_right-46, floor+10, blue_right-37, 540),
            ('floor', 'ink', 0, floor, params['floor_end'], floor+10),
            ('lower-division', 'ink', 346, floor+10, 353, 540),
        ],
        'far-divisions': [
            ('upper-tie', 'ink', red_right+11, 89, drop_x-11, 95),
            ('descending-upright', 'ink', drop_x-11, 0, drop_x, drop_base),
            ('yellow-cap', 'ink', drop_x, yellow_top-8, 960, yellow_top),
            ('yellow-sill', 'ink', drop_x-96, drop_base-10, 960, drop_base),
        ],
    }


def render(params, output, svg=None):
    palette = params['palette']
    picture = Image.new('RGB', (WIDTH, HEIGHT))
    pen = ImageDraw.Draw(picture)
    root = ET.Element('svg', {
        'xmlns': 'http://www.w3.org/2000/svg', 'width': str(WIDTH),
        'height': str(HEIGHT), 'viewBox': f'0 0 {WIDTH} {HEIGHT}',
        'shape-rendering': 'crispEdges', 'role': 'img', 'aria-labelledby': 'art-title',
    })
    ET.SubElement(root, 'title', id='art-title').text = TITLE
    for group_id, rectangles in compose(params).items():
        group = ET.SubElement(root, 'g', id=group_id)
        for name, pigment, x0, y0, x1, y1 in rectangles:
            left, top, right, bottom = (round(n*SCALE) for n in (x0, y0, x1, y1))
            color = palette[pigment]
            pen.rectangle((left, top, right-1, bottom-1), fill=color)
            ET.SubElement(group, 'rect', {
                'id': name, 'x': str(left), 'y': str(top),
                'width': str(right-left), 'height': str(bottom-top), 'fill': color,
            })
    metadata = PngImagePlugin.PngInfo()
    metadata.add_text('Title', TITLE)
    picture.save(output, format='PNG', pnginfo=metadata, compress_level=9)
    if svg:
        ET.indent(root, space='  ')
        ET.ElementTree(root).write(svg, encoding='utf-8', xml_declaration=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path('rendered.png'))
    parser.add_argument('--svg', type=Path, help='also write the editable vector artwork')
    parser.add_argument('--params', type=Path, default=ARTIST_DIR / 'parameters.json')
    options = parser.parse_args()
    render(json.loads(options.params.read_text(encoding='utf-8')), options.output, options.svg)


if __name__ == '__main__':
    main()
