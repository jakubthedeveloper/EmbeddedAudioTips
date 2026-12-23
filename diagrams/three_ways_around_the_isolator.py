"""How the isolation of a device can be lost. Drawn from the wiring rules in Samplotron's docs/documentation.md."""

from ground_ring_closed_and_open import band
from sketch import SOFT, Drawing

ROW = 165


def draw():
    d = Drawing(
        900, 400,
        "Three ways to lose the isolation",
        "First, a wire joins the supply ground and the sampler ground. Second, both sockets touch the "
        "same metal box, which joins the two grounds. A meter finds these two. Third, a USB cable runs "
        "from the sampler to a computer that is also joined to the mixer, so the ring goes around the "
        "isolator. A meter does not show that one, so unplug USB when you play.",
    )
    for x in (308, 592):
        d.wire((x, 66), (x, 376))

    d.text(24, 76, "1. A wire across", size=16, bold=True)
    band(d, (80, ROW), (80, 255), (232, 255), (232, ROW))
    d.wire((80, ROW), (80, 255), (232, 255), (232, ROW))
    _sides(d, 80, 232)
    d.text(156, 280, "ground to ground", anchor="middle")
    d.text(24, 345, "A meter finds it.", size=15)

    d.text(328, 76, "2. The metal box", size=16, bold=True)
    path = ((374, ROW), (374, 255), (526, 255), (526, ROW))
    band(d, *path)
    d.wire(*path)
    d.parts.append(
        f'<rect x="326" y="106" width="248" height="149" rx="6" fill="none" stroke="{SOFT}" stroke-width="5"/>'
    )
    d.dot(374, 255)
    d.dot(526, 255)
    _sides(d, 374, 526)
    d.text(450, 280, "both sockets touch the metal", anchor="middle")
    d.text(328, 345, "A meter finds it.", size=15)

    d.text(612, 76, "3. The USB cable", size=16, bold=True)
    ring = ((665, 135), (825, 135), (825, 265), (665, 265), (665, 135))
    band(d, *ring)
    d.wire(*ring)
    d.box(665, 135, 96, 50, "Sampler")
    d.box(825, 135, 86, 50, "Mixer")
    d.box(665, 265, 96, 50, "Computer")
    d.box(825, 265, 86, 50, "Mains", "or USB")
    d.text(678, 205, "USB")
    d.text(747, 116, "audio", anchor="middle")
    d.text(612, 345, "A meter won't show it.\nUnplug USB when you play.", size=15)
    return d


def _sides(d, left, right):
    d.box(left, ROW, 80, 56, "Supply", "side")
    d.box(right, ROW, 80, 56, "Sampler", "side")
    middle = (left + right) / 2
    d.text(middle, ROW - 38, "isolator", anchor="middle", color=SOFT)
    d.wire((middle, ROW - 28), (middle, ROW + 28), kind="digital")
