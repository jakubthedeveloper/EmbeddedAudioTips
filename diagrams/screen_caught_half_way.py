"""What the screen shows while a new picture is being sent, in two orders. Calculated.

This file also holds the calculation for the other screen_*.py diagrams. It repeats the drawing calls of the
oscilloscope (src/visualizations/OscilloscopeVisualization.cpp) and counts the bytes that TFT_eSPI 2.5.43 sends
for them to an ILI9488: 11 bytes to choose a place, 3 bytes for each dot, 40 million bits a second.
Only the data is counted. The program's own work and the pauses between transfers come on top.
"""

import math

from sketch import FILLS, INK, KINDS, SOFT, Drawing

W, H = 480, 320
CLOCK = 40e6
BLACK, GRID, EDGE, LINE = "black", "grid", "edge", "line"
GRID_X = [n * (W - 1) // 10 for n in range(11)]
GRID_Y = [n * (H - 1) // 8 for n in range(9)]


class Link:
    """Counts the bytes and remembers when each dot changed."""

    def __init__(self):
        self.sent, self.dots, self.log, self.column, self.row = 0, 0, [], None, None

    def ms(self):
        return self.sent * 8 / CLOCK * 1000

    def _dot(self, x, y, what):
        self.sent += 3
        self.dots += 1
        self.log.append((self.ms(), x, y, what))

    def block(self, x, y, width, height, what):
        left, top, right, bottom = max(x, 0), max(y, 0), min(x + width, W), min(y + height, H)
        if right <= left or bottom <= top:
            return
        self.sent += 11
        self.column = self.row = None
        for row in range(top, bottom):
            for column in range(left, right):
                self._dot(column, row, what)

    def pixel(self, x, y, what):
        self.sent += 5 * (self.column != x) + 5 * (self.row != y) + 1
        self.column, self.row = x, y
        self._dot(x, y, what)

    def line(self, x0, y0, x1, y1, what):
        """TFT_eSPI::drawLine, which sends straight runs instead of single dots."""
        steep = abs(y1 - y0) > abs(x1 - x0)
        if steep:
            x0, y0, x1, y1 = y0, x0, y1, x1
        if x0 > x1:
            x0, x1, y0, y1 = x1, x0, y1, y0
        dx, dy, step, start = x1 - x0, abs(y1 - y0), 1 if y0 < y1 else -1, x0
        error = dx >> 1

        def run(end, single):
            length = end - start + 1
            if length == 1 and single:
                self.pixel(*((y0, start) if steep else (start, y0)), what)
            elif steep:
                self.block(y0, start, 1, length, what)
            else:
                self.block(start, y0, length, 1, what)

        for x in range(x0, x1 + 1):
            error -= dy
            if error < 0:
                run(x, True)
                y0 += step
                start = x + 1
                error += dx
        if start <= x1:
            run(x1, False)


def draw_grid(link):
    for x in GRID_X:
        link.block(x, 0, 1, H, GRID)
    for y in GRID_Y:
        link.block(0, y, W, 1, GRID)
    for x, y, width, height in ((0, 0, W, 1), (0, H - 1, W, 1), (0, 1, 1, H - 2), (W - 1, 1, 1, H - 2)):
        link.block(x, y, width, height, GRID)


def erase_column(link, wave, x):
    near = wave[max(0, x - 1)], wave[x], wave[min(W - 1, x + 1)]
    top, bottom = max(0, min(near) - 3), min(H - 1, max(near) + 3)
    link.block(x, top, 1, bottom - top + 1, BLACK)
    if x in GRID_X:
        link.block(x, top, 1, bottom - top + 1, GRID)
    for y in GRID_Y:
        if top <= y <= bottom:
            link.pixel(x, y, GRID)


def draw_column(link, wave, x):
    for offset, what in ((-2, EDGE), (2, EDGE), (-1, LINE), (0, LINE), (1, LINE)):
        y = min(max(wave[x] + offset, 0), H - 1)
        if x == 0:
            link.pixel(x, y, what)
        else:
            link.line(x - 1, min(max(wave[x - 1] + offset, 0), H - 1), x, y, what)


def clear_everything(old, new):
    link = Link()
    link.block(0, 0, W, H, BLACK)
    draw_grid(link)
    for x in range(W):
        draw_column(link, new, x)
    return link


def erase_wave_first(old, new):
    """The same work as column by column, but all the erasing comes before all the drawing."""
    link = Link()
    for x in range(W):
        erase_column(link, old, x)
    for x in range(W):
        draw_column(link, new, x)
    return link


def column_by_column(old, new):
    link = Link()
    for x in range(W):
        erase_column(link, old, x)
        draw_column(link, new, x)
    return link


def wave(hertz=110, size=1900, phase=0.0, window_ms=20):
    """The height of the line in each column, with the scale of the oscilloscope. 1900 is a loud signal."""
    samples = 24000 * window_ms // 1000
    heights = []
    for x in range(W):
        value = size * math.sin(2 * math.pi * hertz * x * samples / W / 24000 + phase)
        heights.append(min(max(int((H - 1) * 0.5 - value * (H * 0.85 * 0.5 / 1900)), 3), H - 4))
    return heights


OLD, NEW = wave(), wave(phase=-0.9)


def path(d, points, color, width):
    if len(points) > 1:
        d.parts.append(f'<path d="M{"L".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="none" '
                       f'stroke="{color}" stroke-width="{width}"/>')


def screen(d, left, top, scale, old_grid_from=0, grid=True, old=lambda x, y: False, new=lambda x: False, seam=None):
    """A small screen. old and new say which parts of the two waves are there."""
    d.parts.append(f'<rect x="{left - 4}" y="{top - 4}" width="{W * scale + 8:g}" height="{H * scale + 8:g}" rx="5" '
                   f'fill="{INK}" stroke="{SOFT}" stroke-width="2"/>')
    if grid:
        for x in GRID_X:
            path(d, [(left + x * scale, top + old_grid_from * scale), (left + x * scale, top + H * scale)], SOFT, 1)
        for y in GRID_Y:
            if y >= old_grid_from:
                path(d, [(left, top + y * scale), (left + W * scale, top + y * scale)], SOFT, 1)
    for heights, there in ((OLD, old), (NEW, lambda x, y: new(x))):
        run = []
        for x, y in enumerate(heights):
            if there(x, y):
                run.append((left + x * scale, top + y * scale))
            else:
                path(d, run, FILLS["analog"], 3)
                run = []
        path(d, run, FILLS["analog"], 3)
    if seam is not None:
        x = left + seam * scale
        d.parts.append(f'<path d="M{x:.1f},{top - 10}V{top + H * scale + 10:.1f}" stroke="{KINDS["analog"][0]}" '
                       f'stroke-width="2" stroke-dasharray="4 3"/>')


def draw():
    full, columns = clear_everything(OLD, NEW), column_by_column(OLD, NEW)
    wiped = (11 + 3 * W * H) * 8 / CLOCK * 1000
    grid_link = Link()
    draw_grid(grid_link)
    grid_done = wiped + grid_link.ms()

    half_wave = next(t for t, x, _, kind in full.log if kind == LINE and x == W // 2)
    third, two_thirds = (next(t for t, x, _, kind in columns.log if kind == LINE and x == n) for n in (W // 3, 2 * W // 3))
    d = Drawing(
        900, 514, "What the screen shows while the new picture is on its way",
        f"Eight small screens with a grid and a wave. Upper row, clear everything and draw again, {full.ms():.0f} ms: "
        f"the old picture at 0 ms, the upper half black at {wiped / 2:.0f} ms, only the grid and no wave at {grid_done:.0f} ms, "
        f"half of the new wave at {half_wave:.0f} ms. Lower row, column by column, {columns.ms():.0f} ms: the old picture at 0 ms, "
        f"then the new wave on the left and the old wave on the right of a line that moves to the right, at {third:.0f} ms and "
        f"{two_thirds:.0f} ms, and the new picture at {columns.ms():.0f} ms. In the lower row there is a wave on the screen all the time. "
        "The new wave is shifted here so that you can tell it from the old one. "
        "Calculated for a loud 110 Hz tone, 480 by 320 dots, 3 bytes a dot, 40 million bits a second, counting only the data.",
    )
    scale, lefts = 200 / W, (28, 244, 460, 676)
    rows = (
        (66, f"Clear everything, then draw: {full.ms():.0f} ms", (
            ("0 ms: the old picture", dict(old=lambda x, y: True)),
            (f"{wiped / 2:.0f} ms: half wiped", dict(old_grid_from=H // 2, old=lambda x, y: y > H // 2)),
            (f"{grid_done:.0f} ms: no wave at all", {}),
            (f"{half_wave:.0f} ms: half a wave", dict(new=lambda x: x <= W // 2)),
        )),
        (268, f"Column by column: {columns.ms():.0f} ms", (
            ("0 ms: the old picture", dict(old=lambda x, y: True)),
            (f"{third:.0f} ms: new | old", dict(new=lambda x: x <= W // 3, old=lambda x, y: x > W // 3, seam=W // 3)),
            (f"{two_thirds:.0f} ms: new | old", dict(new=lambda x: x <= 2 * W // 3, old=lambda x, y: x > 2 * W // 3, seam=2 * W // 3)),
            (f"{columns.ms():.0f} ms: the new picture", dict(new=lambda x: True)),
        )),
    )
    for top, name, screens in rows:
        d.text(24, top + 4, name, size=16, bold=True)
        for left, (caption, parts) in zip(lefts, screens):
            screen(d, left, top + 24, scale, **parts)
            d.text(left + 100, top + 180, caption, anchor="middle", size=15)
    d.text(24, 474, "The new wave is shifted here so that you can tell it from the old one.", color=SOFT)
    d.text(24, 496, "Calculated for a loud 110 Hz tone: only the data, 480 x 320 dots, 3 bytes each, 40 million bits a second.", color=SOFT)
    return d
