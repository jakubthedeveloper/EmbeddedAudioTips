"""One loud hit through a limiter without and with look-ahead. Calculated with the rules of Samplotron's sampler_mixer.cpp.

Without: the gain falls at the moment when the wave is over the ceiling. With: the wave waits 64 samples,
the gain reaches its new value within 32 and holds it. Recovery is a factor exp(1 / (44100 * 0.05)) for each sample.
"""

import math

from sketch import GLOW, SOFT, Drawing

RATE = 44100
AHEAD = 64
RAMP = 32
BACK = math.exp(1 / (RATE * 0.05))
HIT = 2.0  # ms
END_MS = 9.0
COUNT = int(END_MS * RATE / 1000)


def mix(n):
    ms = n * 1000 / RATE
    quiet = 0.25 * math.sin(2 * math.pi * 0.5 * ms)
    if ms < HIT:
        return quiet
    after = ms - HIT
    return quiet + 2.3 * math.sin(2 * math.pi * 0.2 * after) * math.exp(-after / 9)


def without():
    gain, gains, out = 1.0, [], []
    for n in range(COUNT):
        peak = abs(mix(n))
        gain = min(gain * BACK, 1.0, 1 / peak if peak > 1 else 1.0)
        gains.append(gain)
        out.append(mix(n) * gain)
    return gains, out


def with_look_ahead():
    gain, gains, out = 1.0, [], []
    line = [[0.0, 1.0] for _ in range(AHEAD)]
    # Start early, so that the waiting line is already full of the quiet tone at n = 0.
    for n in range(-AHEAD, COUNT):
        place = n % AHEAD
        value, limit = line[place]
        gain = min(limit, gain * BACK, 1.0)
        if n >= 0:
            gains.append(gain)
            out.append(value * gain)
        peak = abs(mix(n))
        needed = 1 / peak if peak > 1 else 1.0
        if needed < 1:
            for i in range(1, AHEAD):
                later = line[(place + i) % AHEAD]
                later[1] = min(later[1], gain + (needed - gain) * min(i, RAMP) / RAMP)
        line[place] = [mix(n), needed]
    return gains, out


def draw():
    d = Drawing(
        940, 640,
        "Seeing the loud place before it is played",
        "One loud hit over a quiet tone, through two limiters, calculated. The sum is the same in both and its first top is well over the ceiling. "
        "Without look-ahead the limiter turns down in the moment when the wave is already over the ceiling, so the first top comes out flat. "
        "With look-ahead the sum waits 1.45 milliseconds. The limiter sees the loud place come in, turns down while it waits, and the whole hit "
        "comes out with a round top, 1.45 milliseconds later. After that the gain climbs back slowly.",
    )
    d.text(24, 58, "Calculated for one loud hit over a quiet tone. The dotted lines are the ceiling.", color=SOFT)
    wave_in = [mix(n) for n in range(COUNT)]
    first_over = next(n for n in range(COUNT) if abs(wave_in[n]) > 1)
    top = max(range(COUNT), key=lambda n: wave_in[n])
    columns = ((110, "Without look-ahead", without(), 0), (540, "With look-ahead, as in my sampler", with_look_ahead(), AHEAD))
    for left, name, (gains, out), late in columns:
        right = left + 376
        d.text(left, 92, name, size=17, bold=True)
        lanes = (
            (108, 268, (-2.2, 2.2), wave_in, "digital"),
            (300, 380, (0, 1.1), gains, "plain"),
            (412, 572, (-2.2, 2.2), out, "analog"),
        )
        charts = [d.chart(left, a, right, b, (0, END_MS), span) for a, b, span, _, _ in lanes]
        ms = lambda n: n * 1000 / RATE
        x1, x2 = charts[0].x(ms(first_over)), charts[0].x(ms(first_over + late))
        if late:
            d.parts.append(f'<rect x="{x1:g}" y="108" width="{x2 - x1:g}" height="464" fill="{GLOW}"/>')
        else:
            flat = next(n for n in range(first_over, COUNT) if abs(out[n]) < 0.999)
            box = charts[2]
            d.parts.append(f'<rect x="{box.x(ms(first_over)) - 3:g}" y="{box.y(1) - 14:g}" width="{box.x(ms(flat)) - box.x(ms(first_over)) + 6:g}" height="28" rx="6" fill="{GLOW}"/>')
            d.text(box.x(ms(flat)) + 12, box.y(1) - 10, "the first top is flat", size=15)
        for number, (c, (_, _, _, values, kind)) in enumerate(zip(charts, lanes)):
            if number != 1:
                for sign in (1, -1):
                    d.wire((c.left, c.y(sign)), (c.right, c.y(sign)), kind="power")
            else:
                c.y_axis({0: "0", 1: "1"}, "")
            c.curve([(ms(n), v) for n, v in enumerate(values)], kind=kind)
        if late:
            x = charts[2].x(ms(top + late))
            d.text(x + 26, charts[2].y(1) - 10, "round", size=15)
            d.text((x1 + x2) / 2, 592, "waits 1.45 ms", anchor="middle", size=15)
        lowest = min(gains)
        c = charts[1]
        d.text(c.right, c.y(lowest) + 22, f"down to {lowest:.2f}, then slowly back", anchor="end")
    for y, words in ((176, "Sum of\nall\nsounds"), (330, "The\ngain"), (484, "What\ngoes\nout")):
        d.text(24, y, words, size=15, bold=True)
    d.text(24, 616, f"Each part of the drawing is {END_MS:g} ms long. On the right everything comes out 1.45 ms later, also when nothing is too loud.", size=15)
    return d
