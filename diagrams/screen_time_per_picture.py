"""The time to send one picture, whole screen or columns only, for four sounds. Calculated, see screen_caught_half_way.py."""

from screen_caught_half_way import clear_everything, column_by_column, wave
from sketch import FILLS, INK, KINDS, PAPER, SOFT, Drawing

SOUNDS = (("silence", wave(size=0)), ("110 Hz", wave(110)), ("440 Hz", wave(440)), ("1000 Hz", wave(1000)))


def draw():
    values = [(name, clear_everything(w, w).ms(), column_by_column(w, w).ms()) for name, w in SOUNDS]
    listed = ". ".join(f"{name}: {full:.0f} and {columns:.0f} ms" for name, full, columns in values)
    d = Drawing(
        900, 440, "How long does one picture take?",
        f"Pairs of bars, clearing the whole screen first and then column by column. {listed}. A line marks 40 ms, the most "
        "for 25 pictures a second. Column by column is below it for silence, 110 and 440 Hz and above it for 1000 Hz. "
        "Calculated for loud tones and a window of 20 ms, counting only the data. The program's own work comes on top.",
    )
    c = d.chart(80, 96, 770, 350, (-0.5, 3.5), (0, 160))
    c.y_axis({0: "0", 40: "40", 80: "80", 120: "120", 160: "160"}, "ms for one picture")
    c.x_axis({n: name for n, (name, *_) in enumerate(values)})
    for n, (_, full, columns) in enumerate(values):
        c.bar(n, full, kind="digital", width=56, shift=-34)
        c.bar(n, columns, kind="analog", width=56, shift=34)
        label = c.y(columns) - 8 if abs(c.y(columns) - c.y(40)) > 20 else c.y(40) - 8  # clear of the line at 40 ms
        for x, y, value in ((c.x(n) - 34, c.y(full) - 8, full), (c.x(n) + 34, label, columns)):
            d.parts.append(f'<rect x="{x - 16:g}" y="{y - 13:g}" width="32" height="16" fill="{PAPER}"/>')
            d.text(x, y, f"{value:.0f}", anchor="middle")
    d.parts.append(f'<path d="M{c.left},{c.y(40):g}H{c.right}" stroke="{INK}" stroke-width="2" stroke-dasharray="6 4"/>')
    d.text(c.right + 8, c.y(40) - 4, "40 ms: 25\npictures a\nsecond", color=INK)
    for x, kind, label in ((330, "digital", "clear the whole screen"), (560, "analog", "column by column")):
        d.parts.append(f'<rect x="{x - 9}" y="51" width="18" height="18" rx="3" fill="{FILLS[kind]}" '
                       f'stroke="{KINDS[kind][0]}" stroke-width="1.5"/>')
        d.text(x + 20, 65, label, size=15)
    d.text(24, 418, "Calculated: loud tones, a window of 20 ms, only the data. The program's own work comes on top.", color=SOFT)
    return d
