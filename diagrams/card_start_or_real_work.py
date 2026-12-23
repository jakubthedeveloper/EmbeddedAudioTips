"""Why a card can start and still fail later: how often a job meets no bad block. Calculated.

The start reads 3 blocks at the chosen speed: sector 0, the first sector of the partition and the FSInfo sector (FatFs in ESP-IDF
v5.5, ff.c, mount_volume; a FAT32 card with a partition table). The check of the sampler is 128 blocks read twice (Samplotron
src/storage_sd.cpp). 30 seconds of its sound are 30 * 88,200 / 512 = 5,168 blocks. Every block fails on its own with the same chance.
"""

from sketch import INK, SOFT, Drawing

JOBS = (("the start", "3 blocks", 3, "digital"), ("my check", "256 blocks", 256, "analog"), ("30 s of mono sound", "5,168 blocks", 5168, "digital"))
GROUPS = (("1 block in 1,000 is bad", 1000), ("1 block in 100 is bad", 100))


def passes(blocks, one_in):
    return 100 * (1 - 1 / one_in) ** blocks


def label(value):
    if value > 99:
        return f"{value:.1f} %"
    return "below 1 %" if 0.01 < value < 1 else f"{value:.0f} %"


def draw():
    d = Drawing(
        900, 490,
        "The start reads too little to notice a rare fault",
        "Bars that show how often no bad block turns up, in two groups. When 1 block in 1,000 is bad: 99.7 percent for the start of "
        "the card, which reads 3 blocks, 77 percent for my check with 256 blocks, and below 1 percent for 30 seconds of mono sound with "
        "5,168 blocks. When 1 block in 100 is bad: 97 percent for the start, 8 percent for my check and 0 percent for the sound. The more blocks you "
        "read, the sooner you meet a bad one. Calculated, as if every block failed by chance on its own. Real faults often come in "
        "groups. A block is 512 bytes, and a bad one still can't be read after the library has tried again.",
    )
    d.text(24, 58, "The more blocks you read, the sooner you meet a bad one", color=SOFT)
    c = d.chart(80, 106, 870, 340, (0, 8), (0, 115))
    c.y_axis({n: f"{n} %" for n in range(0, 101, 25)}, "How often no bad block turns up")
    c.x_axis({})
    for group, (name, one_in) in enumerate(GROUPS):
        middle = 2 + group * 4
        for place, (job, blocks_text, blocks, kind) in enumerate(JOBS):
            x, value = middle + (place - 1) * 1.28, passes(blocks, one_in)
            c.bar(x, value, label(value), kind=kind, width=74)
            d.text(c.x(x), 360, job, anchor="middle", bold=kind == "analog")
            d.text(c.x(x), 379, blocks_text, anchor="middle", color=SOFT)
        d.text(c.x(middle), 412, name, size=16, anchor="middle", bold=True)
    d.text(24, 450, "Calculated, as if every block failed by chance on its own. Real faults often come in groups.", color=INK)
    d.text(24, 472, "A block is 512 bytes. A bad block is one that still can't be read after the library has tried again.", color=SOFT)
    return d
