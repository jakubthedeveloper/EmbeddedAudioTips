"""One short peak and how long the clip light stays on. Calculated.

150 ms hold, 10 ms scan and -3 dBFS: DubVoxBox lib/fx_core/src/fx_config.h and
tasks/D10-clip-led.md. The peak is one half wave of a 1 kHz tone at -2 dBFS.
"""

import math

from sketch import INK, KINDS, LIT, PAPER, SOFT, Drawing

RATE = 44100
THRESHOLD = 10 ** (-3 / 20)
PEAK = 10 ** (-2 / 20)
HOLD_MS, SCAN_MS = 150, 10


def samples():
    """Half a wave of 1 kHz, in samples."""
    return [PEAK * math.sin(2 * math.pi * 1000 * n / RATE) for n in range(23)]


def draw():
    over = sum(value > THRESHOLD for value in samples())
    d = Drawing(
        900, 430,
        "A peak too short to see, a light long enough to see",
        f"Left: one top of a 1 kHz tone at -2 dBFS drawn as single samples. Only {over} samples, about "
        "0.15 milliseconds, are above the line at -3 dBFS. Right: the light on a scale of 300 "
        "milliseconds. Without a hold it would be on for about 10 ms, one round of the program that "
        "drives it. With the hold it is on for at least 150 ms. With a second peak 100 ms after "
        "the first it is on for at least 250 ms, because each peak starts the 150 ms again. Calculated.",
    )
    c = d.chart(70, 105, 360, 335, (0, 0.5), (0, 1))
    d.text(24, 72, "The peak, half a millisecond", size=15, bold=True)
    c.y_axis({1: "0"}, "")
    d.wire((70, c.y(THRESHOLD)), (360, c.y(THRESHOLD)), kind="digital")
    d.text(61, c.y(THRESHOLD) + 5, "-3", size=14, anchor="end", color=SOFT)
    c.x_axis({0: "0", 0.25: "0.25", 0.5: "0.5 ms"})
    for n, value in enumerate(samples()):
        x, y = c.x(n * 1000 / RATE), c.y(value)
        fill = KINDS["analog"][0] if value > THRESHOLD else PAPER
        d.parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{fill}" stroke="{KINDS["analog"][0]}" stroke-width="2"/>')
    d.text(215, 235, f"{over} samples above\nthe line, 0.15 ms", size=14, anchor="middle")

    t = d.chart(440, 105, 860, 335, (0, 300), (0, 1))
    d.text(440, 72, "The light, 300 milliseconds", size=15, bold=True)
    lanes = (
        (122, "No hold: about 10 ms, one round of the program", (20,), SCAN_MS),
        (200, "150 ms hold, my box: at least 150 ms", (20,), HOLD_MS),
        (278, "150 ms hold, two peaks 100 ms apart: at least 250 ms", (20, 120), HOLD_MS),
    )
    for y, label, peaks, hold in lanes:
        d.text(440, y, label, size=14)
        d.wire((440, y + 40), (860, y + 40))
        start, end = t.x(peaks[0]), t.x(peaks[-1] + hold)
        d.parts.append(f'<rect x="{start:g}" y="{y + 18:g}" width="{end - start:g}" height="22" fill="{LIT}"/>')
        for peak in peaks:
            d.parts.append(f'<path d="M{t.x(peak):g},{y + 41:g}l-6,11h12z" fill="{INK}"/>')
    t.x_axis({0: "0", 100: "100", 200: "200", 300: "300 ms"})
    d.parts.append(f'<path d="M447,377l-6,11h12z" fill="{INK}"/>')
    d.text(462, 388, "a peak", size=14)
    d.parts.append(f'<rect x="540" y="377" width="30" height="12" fill="{LIT}"/>')
    d.text(578, 388, "the light is on", size=14)
    d.text(24, 415, "Calculated for one top of a 1 kHz tone at -2 dBFS, 44,100 samples a second. Levels in dBFS.", size=14, color=SOFT)
    return d
