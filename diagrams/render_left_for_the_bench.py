"""What a test on the computer covers in a sound box, and four real faults that were outside of it."""

from sketch import SOFT, Drawing

FAULTS = [
    (127, "Time", "in the first build\nfor the ESP32 every\nblock of sound\ncame too late"),
    (342, "The audio chip", "the drum box popped\nafter a silence,\nbecause of a setting\nin the chip"),
    (557, "Noise", "a hum at 689 Hz,\nbecause the processor\nfell asleep between\nblocks"),
    (772, "After the chip", "my sampler's output jack\nwas about 23 dB quieter\nthan the headphone\nsocket inside *"),
]


def draw():
    d = Drawing(
        900, 440,
        "What a computer can't show",
        "On top the way of the sound through a box: input, audio chip, sound code, audio chip, output. A computer can "
        "check only the sound code, and only its numbers, not its time. Below, four real faults in my boxes that needed the "
        "real device. Time: in the first build for the ESP32 every block of sound came too late. The audio chip: my "
        "drum box popped after a silence because of a setting in the chip. Noise: a hum at 689 hertz, because the "
        "processor fell asleep between blocks. After the chip: the output jack of my sampler was about 23 decibels quieter than the "
        "headphone socket inside. The cause can be a part or a wire. The mixer's gain was not written down for one of these two recordings, so the 23 decibels are a strong hint and not an exact loss.",
    )
    y = 118
    for x, width, label, kind in [
        (92, 116, "input", "plain"), (258, 136, "audio chip", "plain"),
        (450, 168, "sound code", "analog"), (642, 136, "audio chip", "plain"), (808, 116, "output", "plain"),
    ]:
        d.box(x, y, width, 48, label, kind=kind)
    for a, b in ((150, 190), (326, 366), (534, 574), (710, 750)):
        d.wire((a, y), (b, y), arrow=True)
    d.text(450, 80, "a computer can check this", anchor="middle", color=SOFT)
    d.text(450, 166, "and only the numbers, not the time", anchor="middle", color=SOFT)
    d.text(24, 216, "Four faults in my boxes that needed the real device", size=16, bold=True)
    for x, title, text in FAULTS:
        d.box(x, 308, 200, 144, "", kind="digital")
        d.text(x, 262, title, size=16, anchor="middle", bold=True)
        d.text(x, 292, text, size=15, anchor="middle")
    d.text(24, 418, "The pop was heard, the others were measured. * A strong hint: the mixer's gain was not written down for one recording.", color=SOFT)
    return d
