"""Where the tones should go when one repeating job is changed. Calculated from 1000 / 8 ms and 44100 / 128."""

import math

from sketch import SOFT, Drawing

LOW, HIGH = 60, 1000


def draw():
    d = Drawing(
        900, 400,
        "Change one job and see which tone moves",
        "Three lines of frequency. Today there are tones at 100 and 689 Hz. With the knobs read every "
        "8 ms, a tone from the knobs moves from 100 to 125 Hz. With a block of 128 samples, the tone of "
        "the block moves from 689 to 345 Hz, but a tone can stay at 689 Hz, because it is twice 344.5. A mains tone stays at 100 Hz every time.",
    )
    rows = (
        (90, "Today", "knobs every 10 ms,\nblocks of 64 samples", (100, 689), None),
        (185, "Knobs every 8 ms", "only this changed", (125, 689), (100, 125)),
        (280, "Blocks of 128", "only this changed", (100, 345), (689, 345)),
    )
    for y, title, note, tones, move in rows:
        d.text(24, y + 25, title, size=15, bold=True)
        d.text(24, y + 45, note, size=14, color=SOFT)
        chart = d.chart(200, y, 870, y + 60, (math.log(LOW), math.log(HIGH)), (0, 1))
        chart.x_axis({})
        for tone in tones:
            x = chart.x(math.log(tone))
            moved = move and tone == move[1]
            d.wire((x, chart.bottom), (x, chart.top + 14), kind="analog" if moved else "plain")
            d.text(x, chart.top + 8, f"{tone} Hz", size=14, anchor="middle", bold=bool(moved))
        if title == "Blocks of 128":
            d.text(870, chart.top + 8, "can stay: 689 = 2 × 344.5", size=14, anchor="end")
        if move:
            start, end = (chart.x(math.log(f)) for f in move)
            stays = title == "Blocks of 128"
            d.wire((start, chart.bottom), (start, chart.top + (14 if stays else 30)), kind="digital" if stays else "power")
            gap = 5 if end > start else -5
            d.wire((start, chart.top + 38), (end - gap, chart.top + 38), kind="analog", arrow=True)
    d.text(24, 384, "Calculated. A mains tone would stay at 100 Hz in all three.", size=14)
    return d
