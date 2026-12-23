"""The measuring loop: computer, USB mixer, box. DubVoxBox docs/hardware-testing.md, section Setup."""

from sketch import KINDS, SILVER, SOFT, Drawing


def draw():
    d = Drawing(
        900, 512,
        "The loop: play, record, measure",
        "The computer, where the AI runs the script, sends a test sound over USB to channel 3 of a mixer. The aux send "
        "of channel 3 passes it through a DI box used backwards to the input of the echo box. The output of the echo "
        "box goes to channel 1 of the mixer, and from there over USB back to the computer as a recording. A second USB "
        "cable, the serial port, brings text from the box: how loud the sound is at its input. The aux send of channel "
        "1 is all the way down and software monitoring is off, otherwise the sound goes in circles. Speakers and headphones off, everything down "
        "before you connect, then up slowly. Use a line output of the box, never a speaker output, with phantom power "
        "off. The test sound is at -20 dBFS and never above -6. The DI box is there because this box has a microphone input.",
    )
    d.parts.append(
        f'<rect x="275" y="66" width="240" height="300" rx="10" fill="{SILVER}" '
        f'stroke="{KINDS["digital"][0]}" stroke-width="1.5"/>'
    )
    d.text(395, 90, "mixer with USB", size=15, anchor="middle", bold=True)
    d.box(110, 225, 160, 216, "computer", "the AI runs\na script that\nplays, records\nand measures")
    d.text(110, 298, "software\nmonitoring off", anchor="middle", bold=True)
    d.box(395, 145, 190, 62, "channel 3", "sound from the USB")
    d.box(395, 305, 190, 62, "channel 1", "sound from the box")
    d.text(395, 214, "aux send of channel 1:\nall the way down,\nor the sound goes in circles", anchor="middle", bold=True)
    d.box(610, 145, 104, 62, "DI box", "backwards")
    d.box(796, 225, 150, 216, "my echo box", "ESP32 and\ncodec", kind="analog")
    d.wire((190, 145), (300, 145), kind="digital", arrow=True)
    d.text(232, 135, "test sound", anchor="middle")
    d.wire((300, 305), (190, 305), kind="digital", arrow=True)
    d.text(232, 295, "recording", anchor="middle")
    d.wire((490, 145), (558, 145), kind="analog", arrow=True)
    d.text(536, 132, "aux", anchor="middle")
    d.wire((662, 145), (721, 145), kind="analog", arrow=True)
    d.text(691, 132, "input", anchor="middle")
    d.wire((721, 305), (490, 305), kind="analog", arrow=True)
    d.text(620, 295, "line output", anchor="middle")
    d.wire((796, 333), (796, 408), (110, 408), (110, 333), kind="digital", arrow=True)
    d.text(453, 398, "serial port: the box says how loud the sound is at its input", anchor="middle")
    d.text(24, 446, "Speakers and headphones off. Turn everything down before you connect, then up slowly.", bold=True)
    d.text(24, 469, "The test sound is at \u221220 dBFS and never above \u22126. Take a line output of the box, never a speaker output. Phantom power off.")
    d.text(24, 492, "Blue: sound as voltage. Dashed: USB. The DI box is there because my box has a microphone input.", color=SOFT)
    return d
