"""Two listening tests that separate a ground loop from other noise. A reasoned test, no measured data."""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 440,
        "Is it the ring? Two tests",
        "The noise is there with the usual power supply and the mixer, also with USB and MIDI unplugged. Test 1 keeps the supply but "
        "uses headphones instead of the mixer. If there is noise, it comes from the supply or the box. "
        "Only if it is quiet, go to test 2, which uses a power bank and the mixer. If that is noisy, the power "
        "supply is not the cause. If it is quiet too, the ring is the likely cause.",
    )
    rows = (
        (115, "As usual, but USB and MIDI unplugged", "Power supply", "Mixer", None),
        (235, "Test 1: no mixer", "Power supply", "Headphones", ("the supply or the box itself", "go to test 2")),
        (355, "Test 2, only if test 1 was quiet: no supply", "Power bank", "Mixer", ("not the power supply", "the ring is the likely cause")),
    )
    for y, title, source, listener, results in rows:
        d.text(24, y - 40, title, size=16, bold=True)
        d.wire((150, y), (195, y), kind="power", arrow=True)
        d.wire((285, y), (335, y), kind="analog", arrow=True)
        d.box(87, y, 126, 48, source, kind="analog" if source == "Power bank" else "plain")
        d.box(240, y, 90, 48, "Your box")
        d.box(395, y, 120, 48, listener, kind="analog" if listener == "Headphones" else "plain")
        if results is None:
            d.text(490, y + 5, "still noise", size=16, bold=True)
            continue
        noisy, quiet = results
        for offset, heard, meaning in ((-16, "noise", noisy), (24, "quiet", quiet)):
            d.text(490, y + offset, heard, size=16, bold=True)
            d.wire((545, y + offset - 5), (580, y + offset - 5), arrow=True)
            d.text(592, y + offset, meaning, size=15)
    d.text(24, 420, "The blue boxes show what changed. The power bank is not charging.", color=SOFT)
    return d
