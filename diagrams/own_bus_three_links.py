"""Three links in DubVoxBox: the sound, the settings of the codec, and the panel on its own two wires.

DubVoxBox lib/fx_device/src/device_config.h, lib/fx_device_drivers/src/audio_port.cpp and control_task.cpp.
"""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 424,
        "Three links, and only one of them carries the sound",
        "The connections inside DubVoxBox. The ESP32 and the codec sit together in one metal module. Outside it, on "
        "the left, is the panel with the knob converter ADS7830 at address 0x48. Its two I2C wires, SDA on GPIO23 and "
        "SCL on GPIO18, go into the module to the ESP32, are for the panel only and carry the positions of the knobs, "
        "100 times a second. The codec ES8388, at address 0x10, has two other I2C wires, SDA on GPIO33 and SCL on "
        "GPIO32. They stay inside the module, are for the codec only and carry its settings, only at switch-on. A "
        "third link between the ESP32 and the codec, called I2S, carries the sound in both directions, all the time. "
        "The codec has an analog input and an analog output, which leave the module. Other boards can use other pins.",
    )
    d.parts.append(
        f'<rect x="350" y="56" width="528" height="304" rx="10" fill="none" stroke="{SOFT}" stroke-width="1.5"/>'
    )
    d.text(364, 80, "metal module", size=14, color=SOFT)
    d.box(450, 220, 150, 252, "ESP32")
    d.box(110, 268, 160, 110, "Panel", "knob converter\nADS7830\naddress 0x48", kind="plain")
    d.box(785, 220, 150, 252, "Codec", "ES8388\naddress 0x10", kind="analog")

    d.text(268, 194, "I2C, panel only", size=14, anchor="middle", bold=True)
    d.text(268, 214, "knob positions,", size=14, anchor="middle", color=SOFT)
    d.text(268, 232, "100 times a second", size=14, anchor="middle", color=SOFT)
    _wire_pair(d, 190, 375, 262, 268, ("SDA, GPIO23", "SCL, GPIO18"))

    d.text(618, 116, "I2S", size=14, anchor="middle", bold=True)
    d.text(618, 136, "the sound, all the time", size=14, anchor="middle", color=SOFT)
    d.wire((540, 152), (710, 152), kind="digital", arrow=True)
    d.wire((696, 152), (525, 152), kind="digital", arrow=True)

    d.text(618, 214, "I2C, codec only", size=14, anchor="middle", bold=True)
    d.text(618, 234, "settings, at switch-on only", size=14, anchor="middle", color=SOFT)
    _wire_pair(d, 525, 710, 262, 618, ("SDA, GPIO33", "SCL, GPIO32"))

    d.wire((738, 388), (738, 346), kind="analog", arrow=True)
    d.text(738, 406, "analog input", size=14, anchor="middle")
    d.wire((832, 346), (832, 388), kind="analog", arrow=True)
    d.text(832, 406, "analog output", size=14, anchor="middle")
    d.text(24, 406, "As wired in DubVoxBox. Other boards can use other pins.", size=14, color=SOFT)
    return d


def _wire_pair(d, left, right, top, middle, names):
    for number, name in enumerate(names):
        y = top + number * 38
        d.wire((left, y), (right, y), kind="plain")
        d.text(middle, y + 19, name, size=14, anchor="middle")
