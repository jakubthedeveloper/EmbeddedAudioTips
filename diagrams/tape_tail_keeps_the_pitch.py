"""A word and its repeats when TIME goes from 600 to 300 ms: the old tail stays an octave up.

Calculated with the tape of tape_pitch_during_a_turn.py and a feedback of 0.8, without filters.
The same turn through the project's own TapeDelay on a computer gave 440 Hz before and 880 Hz after,
in every later repeat, and 440 Hz for a tone sent in afterwards.
"""

import math

from sketch import GLOW, KINDS, SOFT, Drawing
from tape_pitch_during_a_turn import Tape

TURN, END = 1.0, 3.5
OLD, NEW = 0.0, 2.12  # when each word is sung
WORD, SWINGS = 0.2, 4
FEEDBACK = 0.8
RATE = 1000


def word(t, start):
    x = (t - start) / WORD
    if not 0 <= x < 1:
        return 0.0
    return math.sin(math.pi * x) ** 0.5 * math.sin(2 * math.pi * SWINGS * x)


def echo(start):
    """What comes out of the playing head for the word sung at start, a list of (time, height)."""
    tape = Tape(0.6, 0.3)
    recorded, out = [], []
    for number in range(int(END * RATE)):
        t = number / RATE
        at = (tape.recorded_at(t - TURN) + TURN) * RATE
        value = 0.0
        if at >= 0:
            whole = int(at)
            value = recorded[whole] + (at - whole) * (recorded[whole + 1] - recorded[whole])
        recorded.append(word(t, start) + FEEDBACK * value)
        out.append((t, value))
    return out


def draw():
    d = Drawing(
        900, 440,
        "The old tail stays up, the new word comes back in tune",
        "Two rows over 3.5 seconds. Upper row, what I sing: a word at the start, in black, and a new word at 2.1 seconds, "
        "in blue. Lower row, the echo, with the repeats in the same colors. TIME is 600 ms at first, and the first repeat "
        "comes back at its own pitch. At 1 second TIME goes to 300 ms and the tape speeds up for 0.3 seconds. The next "
        "repeat is already almost an octave up. All later repeats of the old word come every 300 ms, are half as long and "
        "stay an octave higher until they are gone. The new word comes back at its own pitch, every 300 ms, while the last "
        "of the old tail is still there. Calculated for a feedback of 0.8, without the filters of the echo, with the waves "
        "drawn much slower than in a voice.",
    )
    left, right = 40, 870
    top = d.chart(left, 104, right, 172, (0, END), (-1.1, 1.1))
    low = d.chart(left, 246, right, 314, (0, END), (-1.1, 1.1))
    start, end = top.x(TURN), top.x(TURN + 0.3)
    d.parts.append(f'<rect x="{start:.1f}" y="74" width="{end - start:.1f}" height="256" fill="{GLOW}" opacity="0.6"/>')
    d.text((start + end) / 2, 66, "the tape speeds up", anchor="middle", bold=True)
    d.text(start - 8, 90, "TIME 600 ms", anchor="end", color=SOFT)
    d.text(end + 8, 90, "TIME 300 ms", color=SOFT)
    d.text(left, 70, "What I sing", size=15, bold=True)
    d.text(left, 230, "The echo", size=15, bold=True)
    samples = [number / RATE for number in range(int(END * RATE))]
    top.curve([(t, word(t, OLD)) for t in samples if t <= NEW], kind="plain")
    top.curve([(t, word(t, NEW)) for t in samples if t >= NEW], kind="analog")
    low.curve([(t, height) for t, height in echo(NEW) if t >= NEW + 0.3], kind="analog")
    low.curve(echo(OLD), kind="plain")
    blue = KINDS["analog"][0]
    d.text(top.x(OLD), 196, "a word", color=SOFT)
    d.text(top.x(NEW), 196, "a new word", color=blue)
    d.text(low.x(0.7), 352, "own pitch", anchor="middle")
    d.text(low.x(1.7), 352, "an octave up", anchor="middle")
    d.text(low.x(2.92), 352, "old tail, still up", anchor="middle")
    d.text(low.x(2.92), 374, "new word: own pitch", anchor="middle", color=blue)
    d.text(24, 402, "Black: the old word and its repeats. Blue: the new word and its repeats.")
    d.text(24, 424, "Calculated for a feedback of 0.8 without filters. The waves are drawn much slower than in a voice.", color=SOFT)
    return d
