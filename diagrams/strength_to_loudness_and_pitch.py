"""What the strength of a hit does to the loudness and to the pitch in RudeBox.

The formulas are calculateVelocityGain(), calculatePitchDepth() and currentFrequency() in the RudeBox
src/synth_voice.cpp, with the values of include/app_config.h. The first AMP VEL is from its commit ae921da.
"""

from sensitivity_bends_the_curve import between
from sketch import KINDS, SOFT, Drawing

PITCH = 60  # Hz
OCTAVES = 4.5 * 0.5 ** 2  # PITCH DROP in the middle
SEMITONES = 36 * 0.5  # PITCH VEL in the middle
DECAY = 30 * (2400 / 30) ** 0.5  # ms, DECAY in the middle
SILENCE = 0.0001


def level(strength, knob, constant=0.55):
    return between(constant, min(1, strength / 0.9), knob)


def pitch(strength, ms, semitones=SEMITONES):
    depth = OCTAVES * between(0.65, 1, strength) * 12 + semitones * strength
    return PITCH * 2 ** (depth * SILENCE ** (ms / DECAY) / 12)


def draw():
    d = Drawing(
        940, 510,
        "A harder hit is louder and starts higher",
        "Two calculated charts. Left, the loudness of the drum against the strength of the hit. With AMP VEL at maximum the "
        "level goes from 0 to 100 percent and gets there at a strength of 0.9. With AMP VEL at zero it is always 55 percent, "
        "and in the first version it was always 100 percent. The level is without the click. Right, the pitch of the drum in the first 120 milliseconds, "
        "for three hits. All three end near 60 hertz. A hit with a strength of 0.25 starts at 138 hertz, one with 0.6 at "
        "219 hertz and the hardest at 370 hertz. The pitch is calculated for PITCH at 60 hertz and PITCH DROP, PITCH VEL and "
        "DECAY in the middle.",
    )
    c = d.chart(80, 110, 440, 390, (0, 1), (0, 1.1))
    d.text(24, 72, "Loudness", size=16, bold=True)
    c.y_axis({0: "0", 0.25: "25%", 0.5: "50%", 0.75: "75%", 1: "100%"}, "level of the drum")
    c.x_axis({0: "0", 0.25: "0.25", 0.5: "0.5", 0.75: "0.75", 1: "1"}, "strength of the hit")
    c.curve([(0, 1), (1, 1)], kind="digital")
    c.curve([(0, 0.55), (1, 0.55)], kind="plain")
    c.curve([(n / 100, level(n / 100, 1)) for n in range(101)])
    d.text(c.x(0.03), c.y(1) + 20, "AMP VEL at zero, first version", color=KINDS["digital"][0])
    d.text(c.x(0.03), c.y(0.55) - 9, "AMP VEL at zero, now")
    d.text(c.x(0.42), c.y(0.3), "AMP VEL at maximum", bold=True, color=KINDS["analog"][0])

    c = d.chart(560, 110, 900, 390, (0, 120), (0, 400))
    d.text(504, 72, "Pitch", size=16, bold=True)
    c.y_axis({0: "0", 100: "100 Hz", 200: "200 Hz", 300: "300 Hz", 400: "400 Hz"}, "")
    c.x_axis({0: "0", 40: "40", 80: "80", 120: "120 ms"}, "time after the hit")
    for strength, kind in ((1, "analog"), (0.6, "plain"), (0.25, "digital")):
        c.curve([(n, pitch(strength, n)) for n in range(121)], kind=kind)
        d.dot(c.x(0), c.y(pitch(strength, 0)), kind=kind)
    for y, strength, kind, label in ((140, 1, "analog", "strength 1 (hardest)"), (166, 0.6, "plain", "strength 0.6"), (192, 0.25, "digital", "strength 0.25 (soft)")):
        d.wire((680, y), (714, y), kind=kind)
        d.text(722, y + 5, f"{label}: {pitch(strength, 0):.0f} Hz")
    d.text(24, 468, "Calculated with the formulas from the RudeBox program. The level is without the click. The pitch is\n"
           "for PITCH at 60 Hz and PITCH DROP, PITCH VEL and DECAY in the middle.", color=SOFT)
    return d
