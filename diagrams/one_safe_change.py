"""The order of steps for one change on the bench, as in the safety list of tip 03."""

from sketch import Drawing


def draw():
    d = Drawing(
        900, 270,
        "One change, in a safe order",
        "A loop of six steps: mixer down, headphones off your ears, power off, change one thing, "
        "power on, mixer up slowly. Then listen, write it down and go round again to put it back.",
    )
    top, bottom, width = 95, 215, 244
    xs = (150, 450, 750)
    for number, (x, label) in enumerate(zip(xs, ("mixer down", "headphones off your ears", "power off")), start=1):
        d.box(x, top, width, 50, f"{number}. {label}", kind="power")
    for number, (x, label, kind) in enumerate(
        zip(reversed(xs), ("change ONE thing", "power on", "mixer up slowly"), ("analog", "plain", "plain")), start=4
    ):
        d.box(x, bottom, width, 50, f"{number}. {label}", kind=kind)
    for left, right in ((xs[0], xs[1]), (xs[1], xs[2])):
        d.wire((left + width / 2, top), (right - width / 2, top), arrow=True)
        d.wire((right - width / 2, bottom), (left + width / 2, bottom), arrow=True)
    d.wire((xs[2], top + 25), (xs[2], bottom - 25), arrow=True)
    d.wire((xs[0], bottom - 25), (xs[0], top + 25), arrow=True)
    d.text(xs[0] + 14, 151, "listen, write it down,\nthen put it back", size=14)
    return d
