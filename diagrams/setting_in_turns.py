"""How to read a recording in which one setting goes back and forth. The levels are examples, not measurements."""

from sketch import SOFT, Drawing

RESULTS = (
    ("B adds noise", (-71, -62, -70.5, -61.5, -71, -62),
     "Every B is louder than\nevery A. Keep A."),
    ("No difference", (-71, -70.5, -70.5, -71, -71, -70.5),
     "This setup hears none.\nChoose for another reason."),
    ("The setup moves", (-71, -68, -66, -64.5, -62.5, -61),
     "The A parts differ too.\nFind what drifts, then repeat."),
)


def draw():
    d = Drawing(
        900, 452,
        "Three results of A, B, A, B, A, B",
        "Three examples of the noise level in a recording of six parts, where the setting goes A, B, A, B, A, B. The "
        "numbers are made up. 1, B adds noise: the A parts are all near -71 dBFS and the B parts near -62, so every B "
        "is louder than every A. Keep A. 2, no difference: all six are within half a decibel. This setup hears no "
        "difference, so choose for another reason. 3, the setup moves: the level climbs from -71 to -61 through all "
        "six, so the A parts differ from each other as well. Find what drifts and repeat. Speakers off and headphones "
        "off your ears during the test.",
    )
    for number, (title, levels, meaning) in enumerate(RESULTS):
        left = 62 + number * 288
        d.text(left - 38, 74, f"{number + 1}. {title}", size=15, bold=True)
        chart = d.chart(left, 112, left + 212, 304, (0.4, 6.6), (-80, -58))
        chart.y_axis({-80: "\u221280", -70: "\u221270", -60: "\u221260"}, "noise, dBFS")
        for part, level in enumerate(levels, start=1):
            chart.bar(part, level, kind="digital" if part % 2 else "analog", width=24)
        chart.x_axis({part: "AB"[(part + 1) % 2] for part in range(1, 7)})
        d.text(left - 38, 354, meaning)
    d.text(24, 412, "Example numbers, not measured.", color=SOFT)
    d.text(24, 434, "Speakers off and headphones off your ears while the setting changes.", bold=True)
    return d
