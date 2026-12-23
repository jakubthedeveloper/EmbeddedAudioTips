"""What a microphone and a mixer send become after a reversed DI box. Calculated in docs/analog of DubVoxBox."""

from sketch import FILLS, INK, KINDS, ON_FILL, SOFT, Drawing

LEFT, SCALE = 250, 46
LIMIT = 1.4


def draw():
    d = Drawing(
        900, 430,
        "Backwards, a mixer's line level becomes far too big",
        "Four bars of voltage, calculated for a typical 1:10 DI box without load. A loud voice close to an SM58 "
        "gives 0.04 volt and becomes 0.4 volt after the reversed DI box. A mixer send at line level, plus 4 dBu, "
        "gives 1.2 volts and would become 12 volts. More than about 1.4 volts can damage the audio chip on my board "
        "when the DI box goes straight into its line input. The voice stays below that and the mixer goes far above it. "
        "Turn the aux send and the aux master all the way down before you connect the cable. A real transformer may distort before it reaches 12 volts.",
    )
    limit = LEFT + LIMIT * SCALE
    d.wire((limit, 84), (limit, 312), kind="power")
    d.text(limit + 10, 92, "more than about 1.4 V at its line input can damage my audio chip", color=KINDS["power"][0])
    _group(d, 130, "A loud voice, close", "SM58 microphone", 0.04, 0.4, "0.04 V", "0.4 V")
    _group(d, 236, "A mixer's aux send", "at line level, +4 dBu", 1.2, 12, "1.2 V", "12 V")
    d.text(24, 346, "Turn the aux send and the aux master all the way down before you connect the cable.", size=15, bold=True)
    d.text(
        24, 376,
        "Calculated for a typical 1:10 box, without load. The chip limit is calculated too, for the DI box\n"
        "connected straight to LINE IN. A real transformer may distort before it reaches 12 V.",
        color=SOFT,
    )
    return d


def _group(d, y, name, note, before, after, before_text, after_text):
    d.text(24, y + 22, name, size=16, bold=True)
    d.text(24, y + 43, note, color=SOFT)
    for row, value, text, kind in (
        (y, before, before_text + " before", "digital"),
        (y + 36, after, after_text + " after the DI box", "analog"),
    ):
        width = value * SCALE
        d.parts.append(f'<rect x="{LEFT}" y="{row}" width="{width:g}" height="26" fill="{FILLS[kind]}" stroke="{KINDS[kind][0]}" stroke-width="1.5"/>')
        inside = width > 300
        x = LEFT + width - 12 if inside else max(LEFT + width, LEFT + LIMIT * SCALE) + 10
        d.text(x, row + 18, text, size=15, bold=True, anchor="end" if inside else "start",
               color=ON_FILL[kind] if inside else INK)
