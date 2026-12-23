"""The bench test: does the noise come from the box or from what follows it?"""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        940, 440,
        "Would an analog knob make your box quieter?",
        "A test in two steps for a box with its volume in the code, always with the mixer at the same setting and turned down before you "
        "switch the box on or off. Step 1: box on, volume in the code at zero, mixer as loud as you need. If it is quiet, the volume in the code is good enough. If there "
        "is noise, go to step 2: box off, cable still in. If the noise is gone, it needs the box to be on, and a "
        "knob can help if it isn't a ground loop. If the noise stays, it comes from after the box, and a knob in the box can't help. Turn "
        "the mixer down first, then the box up. Some codecs mute on pure silence: noise that returns with every quiet note counts as noise.",
    )
    d.box(150, 105, 250, 76, "1. Box on", "code volume at zero,\nmixer as loud as you need", kind="analog")
    d.box(150, 265, 250, 62, "2. Box off", "cable in, same mixer setting", kind="analog")
    d.wire((275, 105), (490, 105), arrow=True)
    d.text(382, 94, "quiet", size=15, anchor="middle", bold=True)
    d.box(705, 105, 420, 62, "No noise to turn down", "the volume in the code is good enough")
    d.wire((150, 143), (150, 234), arrow=True)
    d.text(166, 190, "noise", size=15, bold=True)
    d.wire((275, 250), (380, 250), (380, 215), (490, 215), arrow=True)
    d.text(435, 204, "gone", size=15, anchor="middle", bold=True)
    d.box(705, 215, 420, 62, "It needs the box to be on", "a knob can help, if it isn't a ground loop", kind="analog")
    d.wire((275, 280), (380, 280), (380, 325), (490, 325), arrow=True)
    d.text(435, 314, "stays", size=15, anchor="middle", bold=True)
    d.box(705, 325, 420, 62, "It comes from after the box", "a knob in the box can't help: mixer down first, then box up")
    d.text(24, 392, "Mixer down before you switch the box on or off, then back to the same setting.", size=15, bold=True)
    d.text(24, 420, "Some codecs mute on pure silence: noise that returns with every quiet note counts as noise.", size=15, color=SOFT)
    return d
