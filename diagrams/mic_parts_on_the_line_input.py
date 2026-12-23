"""How the parts of MIC2 hang on the line input, as in tip 14.

From DubVoxBox docs/analog/README.md and the ESP32 Audio Kit V2.2 schematic, page 2.
"""

from sketch import INK, PANEL, SOFT, Drawing


def draw():
    d = Drawing(
        900, 470,
        "The microphone is gone, its parts are not",
        "Simplified circuit, ESP32 Audio Kit V2.2, right channel. My signal goes through 12k, with 15k to "
        "ground, into LINE IN and through a capacitor to the module pin LINEINR. Inside the module that pin "
        "is joined to the pin MIC2N, and both go to the same codec input. From MIC2N a capacitor, most likely "
        "C20, and the resistors R44 and R45 lead to ground. High tones leak away there, and removing that "
        "capacitor was the fix. The microphone capsule between "
        "them, drawn in grey, had been removed long before.",
    )
    d.text(24, 58, "Right channel of the ESP32 Audio Kit V2.2, simplified", color=SOFT)
    line, mic, ground = 125, 280, 375

    # My circuit and the line input
    d.terminal(85, line, "My\nsignal", kind="analog")
    d.wire((90, line), (150, line), kind="analog")
    d.resistor((150, line), (230, line), "12k")
    d.wire((230, line), (380, line), kind="analog")
    d.dot(260, line, kind="analog")
    d.resistor((260, line), (260, 225), "15k")
    d.ground(260, 225)
    d.terminal(385, line, "", side="right", kind="analog")
    d.text(385, line - 18, "LINE IN", anchor="middle")
    d.wire((390, line), (450, line), kind="analog")
    d.capacitor((450, line), (510, line), "C13")
    d.wire((510, line), (600, line), kind="analog")

    # The module
    d.parts.append(
        f'<rect x="600" y="80" width="276" height="235" rx="7" fill="{PANEL}" stroke="{INK}" stroke-width="2"/>'
    )
    d.text(738, 104, "Inside the module", size=15, anchor="middle", bold=True)
    d.wire((600, line), (720, line), (720, 200), kind="analog")
    d.wire((600, mic), (720, mic), (720, 200), kind="analog")
    d.dot(720, 200, kind="analog")
    d.wire((720, 200), (765, 200), kind="analog", arrow=True)
    d.box(815, 200, 96, 56, "codec", "one input")
    d.terminal(600, line, "", kind="analog")
    d.terminal(600, mic, "", kind="analog")
    d.text(612, line + 22, "LINEINR")
    d.text(612, mic + 22, "MIC2N")

    # What was left of the microphone
    d.wire((595, mic), (550, mic), kind="analog")
    d.capacitor((550, mic), (470, mic), "")
    d.text(510, mic - 42, "most likely C20\nremoving it was the fix", anchor="middle")
    d.wire((470, mic), (420, mic), kind="analog")
    d.dot(420, mic, kind="analog")
    d.resistor((420, mic), (420, ground), "R44, R45")
    d.ground(420, ground)
    d.parts.append(
        f'<path d="M416,{mic}H335" fill="none" stroke="{SOFT}" stroke-width="2" stroke-dasharray="3 5"/>'
        f'<circle cx="310" cy="{mic}" r="25" fill="none" stroke="{SOFT}" stroke-width="2" stroke-dasharray="3 5"/>'
    )
    d.text(272, mic - 4, "microphone MIC2:\nremoved long before", anchor="end", color=SOFT)
    d.text(545, 352, "High tones pass the capacitor easily\nand leak to ground. Low tones mostly stay.", bold=True)
    d.text(24, 448, "The order of the parts comes from the board's schematic. Some of the microphone's other parts are left out.", color=SOFT)
    return d
