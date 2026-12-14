"""Draw an editorial graphic from paired, local-time temperature samples."""
import argparse
import csv
import json
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from font_assets import font_path

BASE = Path(__file__).resolve().parent
FACES = {
    "serif": "LiberationSerif-Regular.ttf",
    "sans": "LiberationSans-Regular.ttf",
    "bold": "LiberationSans-Bold.ttf",
    "mono": "LiberationMono-Regular.ttf",
}


def minute_of_day(clock):
    hour, minute = map(int, clock.split(":"))
    return 60 * hour + minute


def elapsed_text(minutes):
    hours, remainder = divmod(minutes, 60)
    if hours and remainder:
        return f"{hours} h {remainder} min"
    if hours:
        return f"{hours} hour" if hours == 1 else f"{hours} hours"
    return f"{minutes} minutes"


def load_data(path):
    with path.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    times = [row["time"] for row in rows]
    minutes = [minute_of_day(time) for time in times]
    if len(rows) < 2 or any(a >= b for a, b in zip(minutes, minutes[1:])):
        raise ValueError("Supply two or more successive times on the same evening.")
    temperatures = {
        "riverside": [float(row["promenade_C"]) for row in rows],
        "inland": [float(row["square_C"]) for row in rows],
    }
    return times, minutes, temperatures


class Page:
    """Drawing coordinates use a 1280 × 720 editorial grid."""
    def __init__(self, config):
        width, height = config["size"]
        if width * 9 != height * 16:
            raise ValueError("Use a 16:9 canvas.")
        self.scale = width / 1280
        self.colors = config["palette"]
        self.image = Image.new("RGB", (width, height), self.colors["paper"])
        self.draw = ImageDraw.Draw(self.image)

    def xy(self, point):
        return tuple(round(v * self.scale) for v in point)

    @lru_cache(maxsize=64)
    def font(self, face, size):
        return ImageFont.truetype(str(font_path(Path("fonts") / FACES[face])), round(size * self.scale))

    def text(self, x, y, words, size, face="sans", color="type", anchor="ls"):
        self.draw.text(self.xy((x, y)), words, anchor=anchor,
                       font=self.font(face, size), fill=self.colors[color])

    def width(self, words, size, face):
        return self.draw.textlength(words, font=self.font(face, size)) / self.scale

    def line(self, points, color, width=1):
        self.draw.line([self.xy(point) for point in points], fill=self.colors[color],
                       width=max(1, round(width * self.scale)), joint="curve")

    def dot(self, x, y, radius, site, color):
        bounds = (*self.xy((x-radius, y-radius)), *self.xy((x+radius, y+radius)))
        method = self.draw.rectangle if site == "inland" else self.draw.ellipse
        method(bounds, fill=self.colors[color])

    def guide(self, x, start, stop):
        y = start
        while y < stop:
            self.line([(x, y), (x, min(y + 2.2, stop))], "guide", 0.7)
            y += 6


def draw_art(config, times, minutes, series):
    page = Page(config)
    threshold = config["threshold_C"]
    events = {}
    for site, values in series.items():
        matches = [i for i, value in enumerate(values) if value < threshold]
        if not matches:
            raise ValueError(f"No sub-threshold sample in {site}.")
        events[site] = matches[0]
    i_river, i_square = events["riverside"], events["inland"]
    if not 0 < i_river < i_square:
        raise ValueError("The layout needs a common warm start and a later inland event.")
    low, high = config["temperature_range_C"]
    if min(min(values) for values in series.values()) < low or max(max(values) for values in series.values()) > high:
        raise ValueError("The plotted temperatures must be within temperature_range_C.")

    def X(i):
        return 106 + 945 * (minutes[i] - minutes[0]) / (minutes[-1] - minutes[0])

    def Y(temp):
        return 538 - 261 * (temp - low) / (high - low)

    last = len(times) - 1
    river, square = series["riverside"], series["inland"]
    label = page.text
    label(56, 41, "EVENING HEAT  /  SYNTHETIC SERIES", 14, "mono", "riverside")
    label(1224, 41, f"{times[0]} — {times[-1]}  /  LOCAL TIME", 14, "mono", "secondary", "rs")
    page.line([(56, 56), (1224, 56)], "grid")
    label(54, 125, config["headline"], 61, "serif")
    label(57, 157, config["deck"], 21)

    # Put each comparison on its actual data column, with event-site reading first.
    events_text = [
        (0, "SUNSET", f"Just {abs(square[0]-river[0]):.1f}°C apart", "secondary", "inland"),
        (i_river, "PROMENADE", "The riverside cools first", "riverside", "riverside"),
        (i_square, "INLAND SQUARE", "The square follows", "inland", "inland"),
    ]
    for index, tag, heading, hue, first in events_text:
        anchor = "rs" if index == i_square else "ls"
        x = X(index)
        label(x, 206, f"{times[index]}  /  {tag}", 13, "mono", hue, anchor)
        label(x, 235, heading, 25, "serif", "type", anchor)
        second = "inland" if first == "riverside" else "riverside"
        words = {"inland": f"{square[index]:.1f}° square", "riverside": f"{river[index]:.1f}° promenade"}
        pieces = [(words[first], first), ("  ·  ", "secondary"), (words[second], second)]
        cursor = x if anchor == "ls" else x - sum(page.width(t, 16, "sans") for t, _ in pieces)
        for text, color in pieces:
            label(cursor, 259, text, 16, "sans", color)
            cursor += page.width(text, 16, "sans")

    # One silhouette between the paired curves keeps the separation readable.
    boundary = [(X(i), Y(v)) for i, v in enumerate(square)]
    boundary += [(X(i), Y(river[i])) for i in reversed(range(len(times)))]
    page.draw.polygon([page.xy(pt) for pt in boundary], fill=page.colors["band"])

    step = config["tick_step_C"]
    ticks = set(range(int(low), int(high) + 1, step)) | {threshold}
    for value in sorted(ticks):
        y = Y(value)
        major = value == threshold
        page.line([(96, y), (X(last) + 10, y)], "threshold" if major else "grid", 1 if major else 0.7)
        label(80, y + 5, f"{value:g}°", 15, "mono", "type" if major else "secondary", "rs")
    label(79, 282, "°C", 14, "mono", "secondary", "rs")

    for index in (0, i_river, i_square):
        bottom = Y(min(square[index], river[index])) if index == 0 else 548
        page.guide(X(index), 270, bottom)

    for site in ("inland", "riverside"):
        values = series[site]
        page.line([(X(i), Y(v)) for i, v in enumerate(values)], site, 3.3)
        for i, value in enumerate(values):
            x, y = X(i), Y(value)
            if i == events[site]:
                page.dot(x, y, 8, site, "paper")
                page.dot(x, y, 5.9, site, site)
                page.dot(x, y, 2.1, site, "paper")
            else:
                page.dot(x, y, 2.3 if i == 0 else 3.3, site, site)
        legend = "INLAND SQUARE" if site == "inland" else "RIVERSIDE PROMENADE"
        label(X(last) + 15, Y(values[last]) + 5, legend, 13, "bold", site)

    for i in range(len(times)):
        important = i in (0, i_river, i_square, last)
        if important or minutes[i] % 60 == 0:
            label(X(i), 568, times[i], 15, "mono", "type" if important else "secondary", "ms")

    start, end = X(i_river), X(i_square)
    center = (start + end) / 2
    duration = elapsed_text(minutes[i_square] - minutes[i_river])
    padding = page.width(duration, 38, "serif") / 2 + 18
    for x, hue, towards in [(start, "riverside", center - padding),
                            (end, "inland", center + padding)]:
        page.line([(x, 579), (x, 618)], hue, 2)
        page.line([(x, 608), (towards, 608)], "secondary")
    label(center, 619, duration, 38, "serif", "type", "ms")
    label(center, 644, f"between the first readings below {threshold:g}°C", 17, "sans", "secondary", "ms")

    page.line([(56, 665), (1224, 665)], "grid")
    label(56, 695, "METHOD", 14, "mono", "type")
    intervals = {b - a for a, b in zip(minutes, minutes[1:])}
    cadence = f" at {intervals.pop()}-minute intervals" if len(intervals) == 1 else ""
    label(134, 695, f"Invented values{cadence}. Points mark samples. Lines join consecutive readings.", 15, "sans", "secondary")
    return page.image


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("final.png"))
    parser.add_argument("--data", type=Path, default=BASE / "evening.csv")
    parser.add_argument("--parameters", type=Path, default=BASE / "parameters.json")
    args = parser.parse_args()
    settings = json.loads(args.parameters.read_text(encoding="utf-8"))
    draw_art(settings, *load_data(args.data)).save(args.output, format="PNG")
