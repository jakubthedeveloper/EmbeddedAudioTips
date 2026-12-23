"""The codec send and the summing stage (U1B) of the DubVoxBox analog board, from its docs/analog/README.md."""

from gain_knob_and_its_curve import op_amp, plus, vref
from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        940, 520,
        "Out to the codec and back into SUM",
        "The output of GAIN splits. The upper way goes through 22 k and the DRY switch to the minus input of SUM, pin "
        "6. The lower way goes through 1 uF, plus to GAIN, and 12 k to the right LINE IN of the audio board, on the jack side of the "
        "board's own capacitor, C13, with 15 k to ground. The codec and the ESP32 make echo and reverb. They come back from the "
        "left channel of the headphone socket through 1 uF and 20 k, plus of the capacitor to the 20 k, to the same pin 6. The plus input, pin 5, is at "
        "4.9 V. 22 k from the output, pin 7, back to pin 6 sets the level: voice 1.0 times, echo 1.1 times what comes back, "
        "calculated. In my box the echo path is 8 dB below the voice, measured. Never wire the point between "
        "12 k and 15 k straight to the pin of the ESP32 module.",
    )
    dry, low = 160, 330
    d.text(24, dry + 5, "from GAIN", bold=True)
    d.wire((105, dry), (208, dry), kind="analog")
    d.dot(135, dry, kind="analog")
    d.resistor((208, dry), (252, dry), "22 k")
    d.wire((252, dry), (330, dry), kind="analog")
    d.dot(330, dry, kind="analog")
    d.dot(385, dry, kind="analog")
    d.wire((330, dry), (381, dry - 22), kind="analog")
    d.text(357, dry - 34, "DRY switch", anchor="middle")
    node = 580
    d.wire((385, dry), (650, dry), kind="analog")
    d.dot(node, dry, kind="analog")
    d.text(470, dry - 12, "voice", anchor="middle", color=SOFT)
    op_amp(d, 650, dry + 25, top="−", bottom="+", pins=("6", "5", "7"))
    d.wire((650, dry + 50), (622, dry + 50), (622, dry + 72), kind="power")
    vref(d, 622, dry + 72)
    d.wire((740, dry + 25), (850, dry + 25), kind="analog", arrow=True)
    d.text(858, dry + 23, "to\nVOLUME", bold=True)
    d.dot(780, dry + 25, kind="analog")
    d.wire((node, dry), (node, 92), (668, 92), kind="analog")
    d.resistor((668, 92), (712, 92), "22 k")
    d.wire((712, 92), (780, 92), (780, dry + 25), kind="analog")

    d.wire((135, dry), (135, 240), kind="analog")
    d.capacitor((135, 240), (135, 250), "1 µF")
    plus(d, 135, 245, side="top")
    d.wire((135, 250), (135, low), (173, low), kind="analog")
    d.resistor((173, low), (217, low), "12 k")
    d.wire((217, low), (300, low), kind="analog", arrow=True)
    d.dot(255, low, kind="analog")
    d.wire((255, low), (255, 350), kind="analog")
    d.resistor((255, 350), (255, 394))
    d.wire((255, 394), (255, 412))
    d.text(238, 376, "15 k", anchor="end")
    d.ground(255, 412)
    d.box(405, low, 210, 84, "Codec and ESP32", "echo and reverb", kind="digital")
    d.text(300, 396, "in: LINE IN, right channel, on the jack\nside of the board's own capacitor (C13)", color=SOFT)
    d.text(300, 440, "out: headphone socket, left channel", color=SOFT)
    d.wire((510, low), (540, low), kind="analog")
    d.capacitor((540, low), (550, low), "1 µF")
    plus(d, 545, low, side="right")
    d.wire((550, low), (node, low), (node, 282), kind="analog")
    d.resistor((node, 238), (node, 282))
    d.wire((node, 238), (node, dry), kind="analog")
    d.text(node - 16, 265, "20 k", anchor="end")
    d.text(620, 325, "The smaller the resistor, the louder:", bold=True)
    d.text(620, 347, "voice: 22 k / 22 k = 1.0 times\necho: 22 k / 20 k = 1.1 times what comes back\n(calculated)")
    d.text(620, 412, "In my box the echo path is 8 dB\nbelow the voice (measured).")
    d.text(24, 480, "Never wire the 12 k / 15 k point straight to the pin of the ESP32 module.", bold=True)
    d.text(24, 502, "Small parts are left out.", color=SOFT)
    return d
