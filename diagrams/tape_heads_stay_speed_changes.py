"""Three moments on the tape while TIME goes from 600 to 300 ms: why the pitch bends and why it returns.

The model of DubVoxBox (lib/fx_core/src/dsp/tape_motor.h): the heads stay a fixed length of tape
apart and only the speed changes. Illustration, drawn as if the new speed came at once.
"""

import math

from sketch import INK, PANEL, RULE, SOFT, TINTS, Drawing

WRITE, PLAY = 250, 690  # the two heads
LEFT, RIGHT = 200, 740  # the piece of tape that is drawn
SLOW_WAVE = 22  # one swing recorded on the slow tape, in pixels
HEIGHT = 46


def wave(d, start, end, length, kind, middle):
    points = [
        (x, middle - 15 * math.sin(2 * math.pi * (x - start) / length))
        for x in range(round(start), round(end) + 1)
    ]
    d.wire(*points, kind=kind)


def head(d, x, middle, label):
    d.parts.append(
        f'<path d="M{x - 9},{middle - HEIGHT / 2 - 14}h18v12l-9,8l-9,-8Z" fill="{INK}"/>'
    )
    if label:
        d.text(x, middle - HEIGHT / 2 - 22, label, anchor="middle", bold=True)


def draw():
    d = Drawing(
        900, 540,
        "The heads stand still, the tape changes speed",
        "Three moments on the same piece of tape between a writing head and a playing head that never move. 1. TIME is "
        "600 ms and the tape is slow. The waves on it are short, and they come out at their own pitch 600 ms later. "
        "2. TIME goes to 300 ms, so the tape runs twice as fast. The sound between the heads was recorded on the slow "
        "tape, so it now comes out an octave higher. The new sound behind it is written with waves twice as long. "
        "3. Only the new sound is left between the heads. It was written and is played at the same speed, so it comes "
        "out at its own pitch, 300 ms later. An illustration, drawn as if the tape changed its speed at once.",
    )
    rows = (
        (142, "1. TIME is 600 ms", "slow tape", None, "own pitch", ""),
        (282, "2. TIME goes to 300 ms", "twice as fast", 426, "an octave up", "recorded slow,\nplayed fast"),
        (422, "3. A moment later", "twice as fast", PLAY + 60, "own pitch", ""),
    )
    for middle, name, speed, border, result, reason in rows:
        top = middle - HEIGHT / 2
        d.parts.append(
            f'<rect x="{LEFT}" y="{top}" width="{RIGHT - LEFT}" height="{HEIGHT}" fill="{PANEL}" '
            f'stroke="{RULE}" stroke-width="1.5"/>'
        )
        if border:
            end = min(border, RIGHT)
            d.parts.append(
                f'<rect x="{WRITE}" y="{top}" width="{end - WRITE}" height="{HEIGHT}" fill="{TINTS["analog"]}"/>'
            )
            wave(d, WRITE, end, 2 * SLOW_WAVE, "analog", middle)
            if end < RIGHT:
                wave(d, end, RIGHT, SLOW_WAVE, "plain", middle)
        else:
            wave(d, WRITE, RIGHT, SLOW_WAVE, "plain", middle)
        first = middle == rows[0][0]
        head(d, WRITE, middle, "writing head" if first else "")
        head(d, PLAY, middle, "playing head" if first else "")
        d.text(24, middle - 4, name, size=15, bold=True)
        d.text(24, middle + 16, speed, color=SOFT)
        d.text(756, middle - 2 if reason else middle + 5, result, size=15, bold=True)
        if reason:
            d.text(756, middle + 17, reason, color=SOFT)
        length = 60 if speed == "slow tape" else 120
        d.wire((LEFT, middle + 38), (LEFT + length, middle + 38), arrow=True)
    d.text(24, 496, "Black: recorded on the slow tape. Blue: recorded on the fast tape. The longer the arrow, the faster the tape.")
    d.text(24, 520, "An illustration. In my box the speed doesn't jump, it glides to the new value in 0.3 seconds.", color=SOFT)
    return d
