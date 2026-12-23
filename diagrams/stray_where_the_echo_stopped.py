"""The way of the echo through DubVoxBox while it was silent, with what each check showed.

DubVoxBox docs/device/stage-2.md ("The silent wet path after a power-on"), lib/fx_device/src/device/box_stage.cpp (the
effects and the clip light come before the mute) and docs/console.md.
"""

from sketch import GLOW, KINDS, SOFT, Drawing

Y = 176
BLOCKS = (
    (112, "codec, input", "sound -> numbers", "digital"),
    (326, "echo and reverb", "keep running", "digital"),
    (556, "mute in the program", "on or off", "analog"),
    (786, "codec, output", "numbers -> sound", "digital"),
)


def draw():
    d = Drawing(
        900, 440,
        "The echo stopped inside the program",
        "The old program. The way of the echo from left to right: the input of the codec, the echo and reverb in the program, a mute in the "
        "program, and the output of the codec. The serial port, where a computer can be connected, leads to the mute, and only "
        "its letter x switches the echo off. What the checks showed while the echo was silent. The clip light still reacted, so "
        "sound came in. The status line kept coming, so the program ran. It said wet=0, so the mute was on. The codec got "
        "only zeros, and its 53 settings were the same as on a working box. The letter w, sent from a computer, "
        "brought the echo back without a restart. Where the x came from was not measured. The direct voice goes around all this on "
        "its own analog way.",
    )
    d.parts.append(f'<rect x="446" y="58" width="220" height="286" rx="10" fill="{GLOW}" opacity="0.5"/>')
    for (x1, *_), (x2, *_), w1, w2 in zip(BLOCKS, BLOCKS[1:], (164, 164, 188), (164, 188, 164)):
        d.wire((x1 + w1 / 2, Y), (x2 - w2 / 2, Y), kind="digital", arrow=True)
    for x, label, note, kind in BLOCKS:
        d.box(x, Y, 188 if kind == "analog" else 164, 60, label, note.replace("->", "→"), kind=kind)
    d.text(556, 84, "serial port", anchor="middle", bold=True)
    d.wire((556, 94), (556, Y - 32), kind="analog", arrow=True)
    d.text(570, 124, "an x mutes it", color=KINDS["analog"][0], bold=True)
    checks = (
        (112, "Sound came in:\nthe clip light\nstill reacted."),
        (326, "The program ran:\nthe status line\nkept coming."),
        (556, "The status line said\nwet=0: muted.\nThe letter w brought\nthe echo back."),
        (786, "It got only zeros.\nIts 53 settings\nwere the same as on\na working box."),
    )
    for x, content in checks:
        d.wire((x, Y + 32), (x, Y + 58), kind="plain")
        d.text(x, Y + 80, content, size=15, anchor="middle")
    d.text(24, 384, "The old program. Checked on the box while the echo was silent. Where the x came from was not measured.\n"
           "The direct voice is not in the drawing: it has its own analog way around all this.", color=SOFT)
    return d
