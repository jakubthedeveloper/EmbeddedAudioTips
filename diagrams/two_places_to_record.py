"""The two places where the test tone was recorded, as in tip 09. Samplotron before the repair."""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 410,
        "One tone, recorded in two places",
        "The sound goes from the program through the codec to the headphone socket of the audio board, then "
        "through a transformer and the volume knob to the output jack. Recording 1 is taken at the output "
        "jack. Recording 2 is taken at the headphone socket and skips the transformer, the knob and the jack. "
        "Both go to the same mixer and computer.",
    )
    y = 145
    # One bracket over the whole row: all six boxes are inside the sampler.
    d.wire((24, 72), (24, 64), (884, 64), (884, 72))
    d.text(454, 56, "all of this is inside the sampler", anchor="middle", color=SOFT)
    for start, end in ((144, 176), (276, 310), (440, 482), (606, 636), (728, 758)):
        d.wire((start, y), (end, y), kind="digital" if start == 144 else "analog", arrow=True)
    d.box(84, y, 120, 64, "Program", "plays the tone", kind="digital")
    d.box(226, y, 100, 64, "Codec", "the chip")
    d.box(375, y, 130, 64, "Headphone", "socket")
    d.box(544, y, 124, 64, "Transformer")
    d.box(682, y, 92, 64, "Volume", "knob")
    d.box(817, y, 118, 64, "Output", "jack")
    # The part that recording 2 leaves out.
    d.wire((458, 104), (884, 104), (884, 186), (458, 186), (458, 104), kind="power")
    d.text(671, 97, "recording 2 skips this part", anchor="middle", bold=True)

    d.box(600, 345, 240, 64, "Mixer and computer", "the recording")
    d.wire((817, 177), (817, 345), (720, 345), kind="analog", arrow=True)
    d.wire((375, 177), (375, 345), (480, 345), kind="analog", arrow=True)
    d.text(805, 247, "Recording 1", size=15, anchor="end", bold=True)
    d.text(805, 267, "through the whole path", anchor="end", color=SOFT)
    d.text(363, 247, "Recording 2", size=15, anchor="end", bold=True)
    d.text(363, 267, "straight from the audio board", anchor="end", color=SOFT)
    return d
