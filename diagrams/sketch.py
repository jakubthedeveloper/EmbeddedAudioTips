"""Small drawing kit for the diagrams in this repository. Standard library only.

A diagram is a Python file in this folder with a draw() function that returns a
Drawing. build.py turns every such file into images/<file name>.svg.

Coordinates are pixels, x to the right and y down. Parts are drawn between two
points on a horizontal or a vertical line.
"""

import math
from html import escape

# Gray, silver and light blue. Scripts take their colours from here and never
# write a colour of their own.
PAPER = "#f3f6f9"
INK = "#26303a"
SOFT = "#5b6874"
PANEL = "#ffffff"  # inside of a block
SILVER = "#dde4eb"  # quiet areas and shading
RULE = "#cfd8e0"  # faint lines
GLOW = "#b5daf0"  # a light blue band that marks a place
LIT = "#d03a4b"  # only for a red LED that is on
# Every signal kind has its own colour and its own line pattern, so a diagram
# still reads in greyscale.
KINDS = {
    "analog": ("#3b8fc6", ""),
    "digital": ("#738292", "7 5"),
    "power": ("#2f4a63", "2 4"),
    "plain": (INK, ""),
}
# A block is tinted lightly with its kind. Letters in the colour of a kind are
# darker than its lines, so that they stay readable.
TINTS = {"analog": "#e4f2fb", "digital": "#e9eef2", "power": "#e3e9ef", "plain": PANEL}
# Bars are filled with a lighter shade than the lines, and ON_FILL is the
# colour of a label that stands on them.
FILLS = {"analog": "#8fc7e8", "digital": "#bac6d0", "power": "#2f4a63", "plain": INK}
ON_FILL = {"analog": INK, "digital": INK, "power": PAPER, "plain": PAPER}
LETTERS = {"#3b8fc6": "#246f9f", "#738292": "#5b6874"}
FONT = "ui-sans-serif, 'Segoe UI', Helvetica, Arial, sans-serif"


class Drawing:
    def __init__(self, width, height, title, description):
        self.width, self.height = width, height
        self.title, self.description = title, description
        self.parts = []
        self.text(24, 34, title, size=19, bold=True)

    # Basics

    def text(self, x, y, content, size=14, anchor="start", bold=False, color=INK):
        weight = "600" if bold else "400"
        color = LETTERS.get(color, color)
        for number, line in enumerate(content.split("\n")):
            self.parts.append(
                f'<text x="{x:g}" y="{y + number * size * 1.3:g}" font-size="{size}" '
                f'font-weight="{weight}" text-anchor="{anchor}" fill="{color}">'
                f"{escape(line)}</text>"
            )

    def wire(self, *points, kind="plain", arrow=False):
        color, dash = KINDS[kind]
        path = " ".join(f"{x:g},{y:g}" for x, y in points)
        dash = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(
            f'<polyline points="{path}" fill="none" stroke="{color}" stroke-width="2"{dash}/>'
        )
        if arrow:
            self._arrow_head(points[-2], points[-1], color)

    def dot(self, x, y, kind="plain"):
        """A joint: the wires that meet here are connected."""
        self.parts.append(f'<circle cx="{x:g}" cy="{y:g}" r="4" fill="{KINDS[kind][0]}"/>')

    def terminal(self, x, y, label, side="left", kind="plain"):
        """An open circle where a cable or a board connects."""
        self.parts.append(
            f'<circle cx="{x:g}" cy="{y:g}" r="5" fill="{PAPER}" '
            f'stroke="{KINDS[kind][0]}" stroke-width="2"/>'
        )
        if side == "left":
            self.text(x - 13, y + 5, label, anchor="end")
        else:
            self.text(x + 13, y + 5, label)

    def box(self, x, y, width, height, label, note="", kind="plain"):
        """A block with a label and an optional smaller note, centred on (x, y)."""
        color = KINDS[kind][0]
        self.parts.append(
            f'<rect x="{x - width / 2:g}" y="{y - height / 2:g}" width="{width:g}" '
            f'height="{height:g}" rx="7" fill="{TINTS[kind]}" stroke="{color}" stroke-width="2"/>'
        )
        note_lines = note.count("\n") + 1 if note else 0
        top = y + 5 - note_lines * 8
        self.text(x, top, label, size=15, anchor="middle", bold=True)
        if note:
            self.text(x, top + 18, note, size=14, anchor="middle", color=SOFT)

    def legend(self, x, y, *kinds):
        for kind in kinds:
            self.wire((x, y), (x + 34, y), kind=kind)
            self.text(x + 42, y + 4, kind, size=14, color=SOFT)
            x += 125

    def chart(self, left, top, right, bottom, x_range, y_range):
        """An area that takes data values instead of pixels. See Chart."""
        return Chart(self, left, top, right, bottom, x_range, y_range)

    # Electronic parts, each drawn from start to end

    def resistor(self, start, end, label=""):
        self._part(start, end, 44, label, '<rect x="-22" y="-8" width="44" height="16" {pen}/>')

    def capacitor(self, start, end, label=""):
        self._part(start, end, 10, label, '<path d="M-5,-14V14M5,-14V14" {pen}/>')

    def diode(self, start, end, label="", schottky=False):
        """Conducts from start to end; the bar (cathode) is on the end side."""
        bar = "M4,-7V-11H10V11H16V7" if schottky else "M10,-11V11"
        self._part(start, end, 20, label, f'<path d="M-10,-10V10L10,0Z{bar}" {{pen}}/>')

    def ground(self, x, y):
        self.parts.append(
            f'<path d="M{x:g},{y:g}v10M{x - 14:g},{y + 10:g}h28M{x - 9:g},{y + 15:g}h18'
            f'M{x - 4:g},{y + 20:g}h8" fill="none" stroke="{INK}" stroke-width="2"/>'
        )

    # Output

    def svg(self):
        body = "\n".join(self.parts)
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width} {self.height}" '
            f'width="{self.width}" height="{self.height}" font-family="{escape(FONT)}" '
            f'role="img" aria-labelledby="title description">\n'
            f'<title id="title">{escape(self.title)}</title>\n'
            f'<desc id="description">{escape(self.description)}</desc>\n'
            f'<rect width="{self.width}" height="{self.height}" rx="12" fill="{PAPER}"/>\n'
            f"{body}\n</svg>\n"
        )

    def _part(self, start, end, body_length, label, shape):
        (x1, y1), (x2, y2) = start, end
        if x1 != x2 and y1 != y2:
            raise ValueError(f"a part must be horizontal or vertical: {start} to {end}")
        length = math.hypot(x2 - x1, y2 - y1)
        if length < body_length:
            raise ValueError(f"no room for the part: {start} to {end}")
        middle_x, middle_y = (x1 + x2) / 2, (y1 + y2) / 2
        angle = math.degrees(math.atan2(y2 - y1, x2 - x1))
        pen = f'fill="{PAPER}" stroke="{INK}" stroke-width="2"'
        half, gap = length / 2, body_length / 2
        self.parts.append(
            f'<g transform="translate({middle_x:g} {middle_y:g}) rotate({angle:g})">'
            f'<path d="M{-half:g},0H{-gap:g}M{gap:g},0H{half:g}" stroke="{INK}" stroke-width="2"/>'
            f"{shape.format(pen=pen)}</g>"
        )
        if y1 == y2:
            self.text(middle_x, middle_y - 22, label, anchor="middle")
        else:
            self.text(middle_x + 20, middle_y + 5, label)

    def _arrow_head(self, before, tip, color):
        angle = math.degrees(math.atan2(tip[1] - before[1], tip[0] - before[0]))
        self.parts.append(
            f'<path d="M0,0L-11,-5.5V5.5Z" fill="{color}" '
            f'transform="translate({tip[0]:g} {tip[1]:g}) rotate({angle:g})"/>'
        )


class Chart:
    """Draws data inside a rectangle of a Drawing. Use one y axis per chart.

    Say on the drawing when a curve is calculated or only an illustration.
    """

    def __init__(self, drawing, left, top, right, bottom, x_range, y_range):
        self.drawing = drawing
        self.left, self.top, self.right, self.bottom = left, top, right, bottom
        self.x_range, self.y_range = x_range, y_range

    def x(self, value):
        low, high = self.x_range
        return self.left + (value - low) / (high - low) * (self.right - self.left)

    def y(self, value):
        low, high = self.y_range
        return self.bottom - (value - low) / (high - low) * (self.bottom - self.top)

    def y_axis(self, ticks, label):
        """Faint lines at the ticks, a dict of value to text, and a label above."""
        for value, text in ticks.items():
            y = self.y(value)
            self._line(self.left, y, self.right, y, RULE, 1)
            self.drawing.text(self.left - 9, y + 4, text, size=14, anchor="end", color=SOFT)
        self.drawing.text(self.left, self.top - 14, label, size=14, color=SOFT)

    def x_axis(self, ticks, label=""):
        self._line(self.left, self.bottom, self.right, self.bottom, SOFT, 1)
        for value, text in ticks.items():
            self.drawing.text(self.x(value), self.bottom + 19, text, size=14, anchor="middle", color=SOFT)
        if label:
            self.drawing.text(self.right, self.bottom + 40, label, size=14, anchor="end", color=SOFT)

    def curve(self, values, kind="analog"):
        """A line through (x, y) data points."""
        self.drawing.wire(*[(round(self.x(x), 1), round(self.y(y), 1)) for x, y in values], kind=kind)

    def bar(self, x_value, y_value, label="", kind="analog", width=20, shift=0):
        """A bar from the bottom of the chart. shift moves it by pixels, for pairs."""
        x, y = self.x(x_value) + shift, self.y(y_value)
        half, corner = width / 2, min(4, self.bottom - y)
        color = KINDS[kind][0]
        self.drawing.parts.append(
            f'<path d="M{x - half:g},{self.bottom:g}V{y + corner:g}q0,{-corner:g} 4,{-corner:g}'
            f'H{x + half - 4:g}q4,0 4,{corner:g}V{self.bottom:g}Z" fill="{FILLS[kind]}" stroke="{color}" stroke-width="1.5"/>'
        )
        if label:
            self.drawing.text(x, y - 8, label, size=14, anchor="middle")

    def _line(self, x1, y1, x2, y2, color, width):
        self.drawing.parts.append(
            f'<path d="M{x1:g},{y1:g}L{x2:g},{y2:g}" stroke="{color}" stroke-width="{width}"/>'
        )
