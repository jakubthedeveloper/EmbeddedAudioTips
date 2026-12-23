"""What one run of tools/codec_check.py plays and what it reports.

Numbers from the run after the repair, 2026-12-21: DubVoxBox docs/analog/README.md, section
Codec path check, and the report of that run. The small pictures are illustrations.
"""

import math

from sketch import PANEL, RULE, SOFT, Drawing

ROWS = (
    ("path", "1. Is everything connected?", "a tone of 1 kHz at\n\u221220 dBFS, 2 seconds",
     "28 dB above the quiet level at the codec\n79 dB above the noise in the recording\nUnder 20 dB in either place: stop"),
    ("silence", "2. How much noise?", "silence, 3 seconds,\necho off and then on",
     "\u221260.0 dBFS with the echo off\n\u221257.6 dBFS with the echo on"),
    ("tone", "3. Is the level right?", "a tone of 1 kHz at\n\u221220 dBFS, 3 seconds",
     "\u221222.5 dBFS (RMS) at the codec's input\n0 samples cut off"),
    ("sweep", "4. What happens to the sound?", "a slide from 20 Hz to\n20 kHz, 6 seconds",
     "echo 7.9 dB below the voice at 1 kHz\neven within 0.4 dB from 50 Hz to 15 kHz\necho's 2nd and 3rd harmonic: \u221258 and \u221262 dB"),
)


def picture(d, name, left, y):
    d.parts.append(f'<rect x="{left}" y="{y - 34}" width="170" height="68" rx="4" fill="{PANEL}" stroke="{RULE}"/>')
    points = []
    for step in range(301):
        part = step / 300
        if name == "silence":
            value = 0
        elif name == "sweep":
            value = math.sin(2 * math.pi * 0.8 * (math.exp(part * 3.4) - 1) / 1.0)
        else:
            value = math.sin(2 * math.pi * 8 * part)
        points.append((round(left + 10 + part * 150, 1), round(y - value * 22, 1)))
    d.wire(*points, kind="analog")


def draw():
    d = Drawing(
        900, 520,
        "One measurement: four questions",
        "Four rows, each with the sound that is played and the numbers that come back, from one run on my echo box. "
        "1, is everything connected: a tone of 1 kHz at -20 dBFS, 2 seconds, is 28 dB above the quiet level at the codec and 79 dB above "
        "the noise in the recording; under 20 dB in either place the script stops. 2, how much noise: silence, 3 "
        "seconds each, gives -60.0 dBFS with the echo off and -57.6 with it on. 3, is the level right: a tone of 1 kHz "
        "at -20 dBFS arrives at the codec's input at -22.5 dBFS RMS with 0 samples cut off. 4, what happens to the sound: "
        "a slide from 20 Hz to 20 kHz in 6 seconds shows the echo 7.9 dB below the voice at 1 kHz, even within 0.4 dB "
        "from 50 Hz to 15 kHz, with its 2nd and 3rd harmonic at -58 and -62 dB. For the test the echo is one plain "
        "copy, a quarter of a second late. The levels in dBFS hold only for the knob positions of that day.",
    )
    d.text(24, 66, "What is played", color=SOFT)
    d.text(560, 66, "What came back (measured on my echo box)", color=SOFT)
    for number, (name, question, played, result) in enumerate(ROWS):
        y = 118 + number * 98
        if number:
            d.wire((24, y - 49), (876, y - 49), kind="digital")
        picture(d, name, 24, y)
        d.text(212, y - 18, question, size=15, bold=True)
        d.text(212, y + 4, played)
        d.wire((482, y), (540, y), arrow=True)
        lines = result.count("\n") + 1
        d.text(560, y + 5 - (lines - 1) * 9.1, result)
    d.text(24, 482, "For the test the echo is one plain copy of the voice, a quarter of a second late.")
    d.text(24, 503, "Levels in dBFS hold only for the knob positions of that day. The waves are illustrations.", color=SOFT)
    return d
