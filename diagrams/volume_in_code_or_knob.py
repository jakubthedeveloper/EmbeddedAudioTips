"""Where the noise ends up when the volume is in the code and when it is a knob after the codec. Calculated.

The levels are an example: at full volume the noise of the codec is 60 dB below the music.
"""

from sketch import FILLS, INK, KINDS, SOFT, Drawing

NOISE = -60
TURN = -20
LEFT, PER_DB = 620, 2.4
FLOOR = -120
ROWS = (
    # title, volume in the code, volume at the knob
    ("Full volume", 0, 0),
    ("Turned down in the code", TURN, 0),
    ("Turned down with the knob", 0, TURN),
)


def minus(value):
    return f"−{-value}" if value < 0 else str(value)


def level_bar(d, y, level, name, kind):
    width = (level - FLOOR) * PER_DB
    d.parts.append(
        f'<rect x="{LEFT}" y="{y:g}" width="{width:g}" height="22" rx="4" fill="{FILLS[kind]}" '
        f'stroke="{KINDS[kind][0]}" stroke-width="1.5"/>'
    )
    d.text(LEFT + 9, y + 16, f"{name} {minus(level)}", color=INK)
    return LEFT + width


def draw():
    d = Drawing(
        940, 512,
        "Turn down before the noise, or after it",
        "Three rows, each with a chain from the program to the codec, which adds its noise, and to the knob. The levels are an "
        "example, calculated in dB. At full volume the music is at 0 and the noise at -60, 60 dB apart. That is a lot of noise: a codec alone can be much quieter, the ES8388 is typically at -96 dB. Turned down by 20 dB "
        "in the code, the music is at -20 and the noise still at -60, so they are only 40 dB apart. Turned down by 20 dB with "
        "the knob, the music is at -20 and the noise at -80, still 60 dB apart. Noise added after the knob is left out.",
    )
    for number, (title, code, knob) in enumerate(ROWS):
        y = 122 + number * 134
        d.text(24, y - 46, title, size=15, bold=True)
        d.box(94, y, 140, 58, "Program", f"volume {minus(code)} dB", kind="analog" if code else "digital")
        d.box(294, y, 140, 58, "Codec", "adds its noise", kind="digital")
        d.box(484, y, 120, 58, "Knob", f"{minus(knob)} dB", kind="analog" if knob else "plain")
        d.wire((164, y), (224, y), kind="digital", arrow=True)
        d.wire((364, y), (424, y), kind="analog", arrow=True)
        d.wire((544, y), (606, y), kind="analog", arrow=True)
        level_bar(d, y - 26, code + knob, "music", "analog")
        end = level_bar(d, y + 4, NOISE + knob, "noise", "digital")
        apart = code - NOISE
        d.text(end + 12, y + 20, f"{apart} dB apart", size=15, bold=True)
    d.text(24, 474, "An example, calculated, with a lot of noise. A codec alone can be much quieter: the ES8388 is typically at −96 dB.\n"
           "Levels in dB. Noise that is added after the knob is left out.", color=SOFT)
    return d
