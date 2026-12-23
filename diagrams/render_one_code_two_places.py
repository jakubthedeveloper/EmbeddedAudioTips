"""The same sound code on the board and on a computer: only what stands on both sides of it changes."""

from sketch import SILVER, SOFT, Drawing

MIDDLE = 450


def draw():
    d = Drawing(
        900, 420,
        "The same sound code in two places",
        "Two rows with one block in the middle that belongs to both, the sound code: numbers in, numbers out. On the "
        "board the numbers come from the input of the audio chip and from the knobs, and go to the output of the "
        "audio chip. On the computer the sound comes from a recording or a calculated note and the knob positions from a text file, "
        "and the result goes to a WAV file to listen to, a picture to look at and tests that say yes or no. The sound code never knows where it "
        "runs.",
    )
    d.parts.append(f'<rect x="24" y="62" width="852" height="140" rx="10" fill="{SILVER}" opacity="0.55"/>')
    d.parts.append(f'<rect x="24" y="222" width="852" height="180" rx="10" fill="{SILVER}" opacity="0.55"/>')
    d.text(40, 86, "On the ESP32", size=16, bold=True)
    d.text(40, 246, "On a computer", size=16, bold=True)

    d.box(150, 122, 200, 38, "audio chip, input", kind="plain")
    d.box(150, 172, 200, 38, "knobs", kind="plain")
    d.box(750, 147, 200, 44, "audio chip, output", kind="plain")

    d.box(150, 288, 200, 56, "recording or note", "made by a program")
    d.box(150, 362, 200, 56, "knob positions", "from a text file")
    d.box(750, 270, 200, 38, "WAV file: listen")
    d.box(750, 320, 200, 38, "picture: look")
    d.box(750, 370, 200, 38, "tests: yes or no")

    left, right = MIDDLE - 95, MIDDLE + 95
    for y in (122, 172):
        d.wire((250, y), (left, y), arrow=True)
    for y in (288, 362):
        d.wire((250, y), (left, y), arrow=True)
    d.wire((right, 147), (650, 147), arrow=True)
    for y in (270, 320, 370):
        d.wire((right, y), (650, y), arrow=True)

    d.box(MIDDLE, 232, 190, 316, "", kind="analog")
    d.text(MIDDLE, 194, "The sound code", size=16, anchor="middle", bold=True)
    d.text(MIDDLE, 222, "numbers in,\nnumbers out", anchor="middle")
    d.text(MIDDLE, 270, "no pins, no chips,\nno files", anchor="middle", color=SOFT)
    return d
