"""How long one spot of the wave stays dark in three drawing orders. Calculated, see screen_caught_half_way.py."""

from screen_caught_half_way import BLACK, LINE, clear_everything, column_by_column, erase_wave_first, wave
from sketch import FILLS, INK, KINDS, SOFT, Drawing

WAVE, SPOT = wave(), 300
PICTURE = 40  # ms from one picture to the next, 25 a second
SHOWN = 240


def dark_times(link, x=SPOT):
    """When the spot goes black and when the line is back."""
    dot = (x, WAVE[x])
    off = next(t for t, column, row, what in link.log if (column, row) == dot and what == BLACK)
    on = next(t for t, column, row, what in link.log if (column, row) == dot and what == LINE and t > off)
    return off, on


def longest_dark(link):
    return max(on - off for off, on in (dark_times(link, x) for x in range(len(WAVE))))


def draw():
    orders = [
        ("Clear the whole screen, then draw", clear_everything(WAVE, WAVE)),
        ("Erase the whole wave, then draw", erase_wave_first(WAVE, WAVE)),
        ("Erase and draw column by column", column_by_column(WAVE, WAVE)),
    ]
    rows = []
    for name, link in orders:
        off, on = dark_times(link)
        rows.append((name, max(PICTURE, link.ms()), off, on))
    words = [f"{rows[0][3] - rows[0][2]:.0f} ms", f"{rows[1][3] - rows[1][2]:.0f} ms", f"{rows[2][3] - rows[2][2]:.2f} ms"]
    d = Drawing(
        900, 452, "One spot of the wave: when is it dark?",
        f"Three time strips of {SHOWN} ms for the same spot of a wave that stands still. Clear the whole screen, then draw: "
        f"dark for {words[0]} in every picture, a new picture each {rows[0][1]:.0f} ms. Erase the whole wave, then draw: dark for "
        f"{words[1]} in every picture, a new picture each 40 ms. Erase and draw column by column: dark for {words[2]}, drawn as "
        "thin lines that are wider than the real gap, a new picture each 40 ms. Calculated for a loud 110 Hz tone, counting only the data. "
        "The second and the third order send the same data.",
    )
    c = d.chart(30, 60, 850, 366, (0, SHOWN), (0, 1))
    for number, (name, period, off, on) in enumerate(rows):
        top = 60 + number * 104
        d.text(30, top + 14, name, size=16, bold=True)
        d.text(850, top + 14, f"dark for {words[number]}, every {period:.0f} ms", size=15, anchor="end")
        d.parts.append(f'<rect x="{c.left}" y="{top + 26}" width="{c.right - c.left}" height="44" fill="{FILLS["analog"]}" '
                       f'stroke="{KINDS["analog"][0]}" stroke-width="1.5"/>')
        start = 0
        while start + off < SHOWN:
            left, right = c.x(start + off), c.x(min(start + on, SHOWN))
            d.parts.append(f'<rect x="{left:.1f}" y="{top + 26}" width="{max(right - left, 1.5):.1f}" height="44" fill="{INK}"/>')
            start += period
    c.x_axis({n: f"{n} ms" if n else "0" for n in range(0, SHOWN + 1, 40)})
    d.text(30, 414, "Blue: the spot is lit. Black: it is dark. Calculated for a loud 110 Hz tone, only the data.", color=SOFT)
    d.text(30, 436, "In the last strip the thin lines are wider than the real gap.", color=SOFT)
    return d
