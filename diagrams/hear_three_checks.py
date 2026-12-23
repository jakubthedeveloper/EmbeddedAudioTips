"""Three checks of the measuring chain itself. The first is general practice; the second and the third
are what DubVoxBox tools/codec_check.py does (at least 20 dB, its PATH_MARGIN_DB)."""

from sketch import SOFT, Drawing

CHECKS = (
    ("1. Without the box", "a tone, straight back",
     "The same tone, clean.",
     "The fault is in the mixer,\na cable or the computer.\nDon't blame the box."),
    ("2. Silence", "nothing is played",
     "A low, steady level.\nWrite it down: nothing\nquieter can be measured.",
     "Hum here is there in every\nlater recording too."),
    ("3. A known tone", "1 kHz at \u221220 dBFS",
     "1 kHz, at least 20 dB\nabove the silence, both at\nthe box and in the recording.",
     "Missing at the box: the way in.\nMissing only in the recording:\nthe way out."),
)


def draw():
    d = Drawing(
        900, 470,
        "Can I trust the setup?",
        "Three checks. 1, without the box: a cable goes from the aux send straight to channel 1 of the mixer and a tone "
        "is played. You should get the same tone back, clean. If not, the fault is in the mixer, a cable or the "
        "computer, not in the box. 2, silence: the box is connected with its effects off and nothing is played. You should get a low, steady "
        "level, and nothing quieter than it can be measured. Hum here is there in every later recording too. 3, a known "
        "tone of 1 kHz at -20 dBFS through the box: it should be 1 kHz and at least 20 dB above the silence, both at the "
        "box and in the recording. Missing at the box means the way in, missing only in the recording means the way "
        "out. In all three, the aux send of channel 1 is all the way down, software monitoring, speakers and headphones are off, and "
        "everything is turned down before a cable is moved. Phantom power is off.",
    )
    for number, (title, sound, good, bad) in enumerate(CHECKS):
        left = 24 + number * 292
        middle = left + 134
        d.text(left, 74, title, size=15, bold=True)
        d.text(left, 95, sound, color=SOFT)
        d.box(left + 42, 162, 84, 86, "mixer", "aux\nchannel 1")
        if number == 0:
            d.wire((left + 84, 144), (left + 226, 144), (left + 226, 184), (left + 84, 184), kind="analog", arrow=True)
            d.text(left + 154, 169, "one cable", anchor="middle")
        else:
            d.box(left + 226, 162, 84, 86, "the box", "effects off" if number == 1 else "", kind="analog")
            d.wire((left + 84, 144), (left + 184, 144), kind="analog", arrow=True)
            d.wire((left + 184, 184), (left + 84, 184), kind="analog", arrow=True)
            d.text(middle, 135, "silence" if number == 1 else "tone", anchor="middle")
        d.text(left, 240, "You should get", bold=True)
        d.text(left, 262, good)
        d.text(left, 330, "If not" if number != 1 else "If it hums", bold=True)
        d.text(left, 352, bad)
        if number:
            d.wire((left - 14, 60), (left - 14, 396), kind="digital")
    d.text(24, 428, "In all three: aux send of channel 1 all the way down, software monitoring off, speakers and headphones off.", bold=True)
    d.text(24, 450, "Turn everything down before you move a cable. Phantom power off.", bold=True)
    return d
