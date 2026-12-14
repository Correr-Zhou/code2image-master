"""Render the paired synthetic retrieval benchmark with native Matplotlib marks."""
import argparse
import json
from pathlib import Path
import sys
sys.dont_write_bytecode = True

import matplotlib
matplotlib.use("Agg")
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Circle, Polygon, Rectangle, Wedge

from analyze import analyze
from font_assets import font_path

ROOT = Path(__file__).resolve().parent
VIRTUAL_WIDTH, VIRTUAL_HEIGHT = 1600, 900


def pct(value):
    return f"{value:.1f}".rstrip("0").rstrip(".") + "%"


class FigurePage:
    def __init__(self, settings):
        self.settings = settings
        self.colors = settings["palette"]
        self.fonts = {name: FontProperties(fname=font_path(Path("fonts") / filename))
                      for name, filename in settings["fonts"].items()}
        self.data = analyze(settings["selected_budget"])
        self.fig = Figure(figsize=(16, 9), facecolor=self.colors["paper"])
        FigureCanvasAgg(self.fig)
        self.ax = self.fig.add_axes([0, 0, 1, 1], aspect="equal")
        self.ax.set(xlim=(0, VIRTUAL_WIDTH), ylim=(VIRTUAL_HEIGHT, 0))
        self.ax.set_axis_off()

    def text(self, x, y, label, size, color="ink", face="sans", align="left",
             knockout=None):
        box = None
        if knockout:
            box = dict(facecolor=self.colors[knockout], edgecolor="none", pad=0.65)
        self.ax.text(x, y, label, va="baseline", ha=align, fontsize=size * .72,
                     fontproperties=self.fonts[face], color=self.colors[color],
                     bbox=box, zorder=6)

    def line(self, xs, ys, color, width=1):
        self.ax.plot(xs, ys, color=self.colors[color], linewidth=width * .72,
                     solid_capstyle="butt", zorder=2)

    def rect(self, x, y, width, height, color, *, raw=False, layer=1):
        self.ax.add_patch(Rectangle((x, y), width, height, edgecolor="none",
                          facecolor=color if raw else self.colors[color], zorder=layer))

    def marker(self, x, y, radius, reranked, color):
        if reranked:
            shape = Circle((x, y), radius)
        else:
            shape = Polygon([(x, y - radius), (x + radius, y),
                             (x, y + radius), (x - radius, y)], closed=True)
        shape.set(facecolor=self.colors[color], edgecolor="none", zorder=4)
        self.ax.add_patch(shape)

    def heading(self, x, y, letter, title, on_dark=False):
        self.text(x, y - 2, letter, 17, "rerank_dark" if on_dark else "rerank", "bold")
        self.text(x + 34, y, title, 27, "white" if on_dark else "ink", "bold")

    def legend(self, x, y, on_dark=False):
        labels = ["Keyword", "+ Reranking"]
        shades = (["keyword_dark", "rerank_dark"] if on_dark else ["keyword", "rerank"])
        for i, (method, shade) in enumerate(zip(labels, shades)):
            lx = x + i * 148
            if on_dark:
                self.line([lx, lx + 30], [y - 5] * 2, shade, 2.5)
                self.marker(lx + 15, y - 5, 5, bool(i), shade)
            else:
                self.rect(lx, y - 11, 26, 8, shade)
            self.text(lx + 37, y, method, 17, "white" if on_dark else "ink")

    def header(self):
        geom = self.settings["layout"]
        self.rect(0, 0, geom["split_x"], geom["body_bottom"], "dark")
        self.text(58, 52, "SYNTHETIC AI RETRIEVAL BENCHMARK", 17, "rerank_dark", "bold")
        for i, title in enumerate(self.settings["title_lines"]):
            self.text(55, 133 + 68 * i, title, 61, "white", "serif")
        self.text(58, 250, f'{self.data["n"]} fictional document questions', 22, "white")
        self.text(58, 280, "Same 16 candidates per question for both methods", 19, "keyword_dark")
        self.line([58, 777], [309, 309], "dark_rule")

    def curve(self):
        d, g = self.data, self.settings["layout"]
        self.heading(58, 358, "A", "Retrieval by passage budget", True)
        self.legend(58, 400, True)
        self.text(58, 443, "Questions with a hit (%)", 17, "white")
        x0, x1 = g["curve_left"], g["curve_right"]
        y0, y1 = g["curve_top"], g["curve_bottom"]
        y = lambda percent: y1 - (y1 - y0) * percent / 100
        xs = [x0 + i * (x1 - x0) / 3 for i in range(4)]
        selected_i = d["budgets"].index(d["selected"])
        selected_x = xs[selected_i]
        self.rect(selected_x - 34, y0 - 8, 68, y1 - y0 + 49, "highlight")
        for tick in [0, 25, 50, 75, 100]:
            self.line([x0 - 3, x1 + 3], [y(tick)] * 2, "dark_rule")
            self.text(x0 - 17, y(tick) + 5, str(tick), 17, "keyword_dark", align="right")
        for row, shade in enumerate(["keyword_dark", "rerank_dark"]):
            values = [100 * n / d["n"] for n in d["by_budget"][row]]
            self.line(xs, [y(v) for v in values], shade, 4)
            for i, val in enumerate(values):
                self.marker(xs[i], y(val), 7.2 if i == selected_i else 6.4, bool(row), shade)
                label_x = xs[i] + (13 if i == 0 else 0)
                label_y = y(val) + (-15 if row else (17 if i == 0 else 25))
                self.text(label_x, label_y, pct(val), 18, "white",
                          "bold" if i == selected_i else "sans",
                          "left" if i == 0 else "center",
                          "highlight" if i == selected_i else "dark")
        for i, budget in enumerate(d["budgets"]):
            self.text(xs[i], y1 + 30, str(budget), 20, "white",
                      "bold" if i == selected_i else "sans", "center")
        self.text((x0+x1)/2, 782, "Passages returned (k, doubling scale)", 18,
                  "white", align="center")

    def selected_budget(self):
        d = self.data
        idx = d["budgets"].index(d["selected"])
        totals = [row[idx] for row in d["by_budget"]]
        gain = 100 * (totals[1] - totals[0]) / d["n"]
        word = {1: "ONE PASSAGE", 2: "TWO PASSAGES", 4: "FOUR PASSAGES", 8: "EIGHT PASSAGES"}
        self.text(892, 52, "AT " + word[d["selected"]], 17, "rerank", "bold")
        self.text(884, 134, f"{gain:+.1f}".rstrip("0").rstrip("."), 77, "rerank")
        self.text(1068, 126, "percentage points", 34, "ink", "serif")
        for i, (label, shade, total) in enumerate(zip(["Keyword", "+ Reranking"],
                                                     ["keyword", "rerank"], totals)):
            lx = 892 + 318 * i
            self.marker(lx + 5, 165, 5, bool(i), shade)
            self.text(lx + 20, 171, label, 18, "muted")
            self.text(lx, 209, f"{total} / {d['n']} hits", 25, "ink", "bold")
        self.line([892, 1542], [239, 239], "rule")

    def grouped_bars(self):
        d = self.data
        self.heading(892, 291, "B", "Hits by question type")
        ns = d["n_by_type"]
        sub = f"{ns[0]} questions per type" if len(set(ns)) == 1 else "Questions per type: " + ", ".join(map(str, ns))
        self.text(892, 330, sub, 18, "muted")
        self.legend(1243, 329)
        left, extent = 1042, 472
        self.line([left, left], [355, 511], "rule")
        for i, qtype in enumerate(d["types"]):
            cy = 376 + 59 * i
            self.text(892, cy + 7, qtype, 19)
            for j, shade in enumerate(["keyword", "rerank"]):
                ratio = d["by_type"][j][i] / ns[i]
                top = cy - 14 + 19 * j
                self.rect(left, top, extent * ratio, 12, shade, layer=3)
                self.text(left + extent * ratio + 9, top + 12, pct(100 * ratio),
                          17, shade, "bold")
        self.line([892, 1542], [536, 536], "rule")

    def error_ring(self):
        self.heading(892, 587, "C", "Why reranking missed")
        self.text(892, 623, "One primary cause per missed question", 18, "muted")
        counts = self.data["miss_counts"]
        total = sum(counts)
        shades = self.colors["cause_colors"]
        cx, cy, radius = 980, 717, 75
        last = -90
        for count, color in zip(counts, shades):
            end = last + count / total * 360
            self.ax.add_patch(Wedge((cx, cy), radius, last, end, width=23,
                                    facecolor=color, edgecolor=self.colors["paper"], lw=1.8))
            last = end
        self.text(cx, cy+6, str(total), 46, "ink", "bold", "center")
        self.text(cx, cy+27, "misses", 16, "muted", align="center")
        labels = ["Name collision", "Wrong edition", "Outside pool"]
        self.text(1414, 654, "Misses", 15, "muted", align="right")
        self.text(1536, 654, "Share", 15, "muted", align="right")
        for i,(name,n,color) in enumerate(zip(labels,counts,shades)):
            baseline = 691 + i*44
            self.rect(1093, baseline-13, 12, 12, color, raw=True)
            self.text(1120, baseline, name, 20)
            self.text(1414, baseline, str(n), 21, "ink", "bold", "right")
            self.text(1536, baseline, pct(100 * n / total), 19, "muted", align="right")

    def footer(self):
        self.line([58, 1542], [839, 839], "rule")
        self.text(58, 875, "Hit = the gold passage is among the first k results.", 17)
        self.text(1542, 875, "Fixed synthetic ranks and labels. Rates describe this cohort only.",
                  17, "muted", align="right")

    def render(self, output):
        self.header()
        self.curve()
        self.selected_budget()
        self.grouped_bars()
        self.error_ring()
        self.footer()
        dpi = self.settings["width"] / 16
        if 9 * dpi != self.settings["height"]:
            raise ValueError("Use a 16:9 canvas.")
        self.fig.savefig(output, dpi=dpi, facecolor=self.colors["paper"])


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("output", type=Path, nargs="?", default=Path("final.png"))
    params = json.loads((ROOT / "parameters.json").read_text())
    FigurePage(params).render(cli.parse_args().output)
