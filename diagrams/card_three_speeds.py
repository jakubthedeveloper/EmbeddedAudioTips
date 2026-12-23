"""How the sampler chooses the speed of its card at every power-on. Samplotron src/storage_sd.cpp on main."""

from sketch import INK, SOFT, Drawing

COLUMNS = ((150, "20 MHz"), (450, "10 MHz"), (750, "4 MHz"))
START, CHECK, USE = 110, 226, 360


def draw():
    d = Drawing(
        900, 476,
        "The sampler tries three speeds at power-on",
        "Three columns, 20, 10 and 4 megahertz. In each one the program starts the card, reads its first 64 kilobytes twice and compares. If both copies "
        "are the same, the check is passed and the sampler uses this speed. If the card doesn't start, a read fails or the copies differ, it goes to the next lower speed. At 4 megahertz "
        "it uses the card whether the check is passed or not, and a failed check goes in the log. If the card doesn't start at 4 megahertz either, "
        "the library stays empty. From the program of the sampler.",
    )
    for number, (x, speed) in enumerate(COLUMNS):
        last = number == 2
        d.box(x, START, 190, 56, f"Start at {speed}")
        d.wire((x, START + 28), (x, CHECK - 34), arrow=True)
        d.text(x + 12, START + 56, "it starts", color=SOFT)
        d.box(x, CHECK, 190, 66, "Read 64 KB twice", "and compare")
        d.wire((x, CHECK + 33), (x, USE - 38), arrow=True)
        d.text(x + 12, CHECK + 68, "passed or not" if last else "passed", color=SOFT)
        d.box(x, USE, 190, 74, f"Use {speed}", "a failed check\ngoes in the log" if last else "", kind="analog")
        if last:
            continue
        bus = x + 150
        d.wire((x + 95, CHECK), (bus, CHECK), (bus, START), (bus + 55, START), arrow=True)
        d.wire((x + 95, START), (bus, START))
        d.dot(bus, START)
        d.text(bus, START - 14, "no start", anchor="middle", color=INK)
        d.text(bus, CHECK + 22, "a read fails\nor differs", anchor="middle", color=INK)
    d.text(24, 430, "If the card doesn't start at 4 MHz either, the library stays empty.", color=INK)
    d.text(24, 454, "From the program of my sampler. 64 KB are 128 blocks of 512 bytes, the first ones on the card.", color=SOFT)
    return d
