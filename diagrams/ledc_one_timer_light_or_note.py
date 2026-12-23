"""How the LED timer of the ESP32 makes a square wave: divider, counter, pin.

The numbers follow the ESP32 Technical Reference Manual (chapter LED PWM Controller) and main/oscillator.cpp and
main/pitch.h of the synthesizer: 80 MHz, a divider with 8 fraction bits, a counter of 12 bits. Calculated for E3.
"""

from sketch import GLOW, SOFT, Drawing

CLOCK, COUNT = 80_000_000, 4096
NOTE = 440 * 2 ** ((52 - 69) / 12)  # E3
STEPS = round(CLOCK * 256 / (NOTE * COUNT))
DIVIDER = STEPS / 256
PERIOD_MS = 1000 * COUNT * DIVIDER / CLOCK
PERIODS = 3


def draw():
    d = Drawing(
        900, 520,
        "An LED timer that plays the note E3",
        "A clock of 80,000,000 ticks a second goes to a divider, set to 118.504, which lets through one tick in about "
        "118.5. A counter counts those ticks from 0 to 4095 and starts again. The pin is at 3.3 volts during the first "
        "half of the count and at 0 volts during the second half. One round takes 6.07 milliseconds, which is 164.81 "
        "hertz, the note E3. Below, three rounds: the counter rises like a ramp and falls back to 0, and the pin makes "
        "a square wave. The divider sets the pitch. The place where the pin goes down sets the width of the wave, which "
        "is the brightness of an LED or the tone color of a note. Calculated.",
    )
    y = 100
    d.box(112, y, 170, 66, "Clock", "80,000,000 a second")
    d.box(330, y, 170, 66, "Divider", f"÷ {DIVIDER:.3f}", kind="analog")
    d.box(548, y, 170, 66, "Counter", "0 to 4095, again")
    d.box(778, y, 196, 66, "Pin", "3.3 V, then 0 V")
    for start, end in ((197, 245), (415, 463), (633, 680)):
        d.wire((start, y), (end, y), arrow=True)
    d.text(330, y + 56, "sets the pitch", size=16, anchor="middle", bold=True)

    left, right = 150, 850
    ramp = d.chart(left, 210, right, 310, (0, PERIODS), (0, COUNT))
    pin = d.chart(left, 366, right, 436, (0, PERIODS), (0, 3.3))
    for n in range(PERIODS):  # the first half of every round, when the pin is high
        x, width = ramp.x(n), ramp.x(n + 0.5) - ramp.x(n)
        d.parts.append(f'<rect x="{x:g}" y="{ramp.top}" width="{width:g}" height="{pin.bottom - ramp.top}" fill="{GLOW}" opacity="0.45"/>')
    ramp.y_axis({0: "0", 2048: "2048", 4096: "4095"}, "The counter")
    pin.y_axis({0: "0 V", 3.3: "3.3 V"}, "The pin")
    ramp.curve([p for n in range(PERIODS) for p in ((n, 0), (n + 1, COUNT))] + [(PERIODS, 0)], kind="plain")
    pin.curve([p for n in range(PERIODS) for p in ((n, 0), (n, 3.3), (n + 0.5, 3.3), (n + 0.5, 0), (n + 1, 0))])

    y = 458
    a, b = pin.x(1), pin.x(2)
    d.wire((a + 45, y), (a, y), arrow=True)
    d.wire((b - 45, y), (b, y), arrow=True)
    d.text((a + b) / 2, y + 5, f"{PERIOD_MS:.2f} ms = {NOTE:.2f} Hz", anchor="middle")
    d.text(24, 500, "Blue: the pin is on. A narrower blue part makes an LED darker. In a note it changes the tone color, not the pitch. Calculated.", color=SOFT)
    return d
