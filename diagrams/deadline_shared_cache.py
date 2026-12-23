"""Why the busy code moved into IRAM: flash code and PSRAM data share one cache per core on the ESP32.

DubVoxBox: docs/platform/FACTS.md (cache rows), tasks/D03a-fast-build-and-hot-code-in-iram.md.
"""

from sketch import INK, RULE, SOFT, Drawing


def side(d, left, title, settings, moved):
    flash, psram, cache = left + 95, left + 305, left + 200
    d.text(left, 66, title, size=16, bold=True)
    d.text(left, 87, settings, color=SOFT)
    d.box(flash, 140, 170, 74, "Flash chip", "rest of the program" if moved else "the program",
          kind="digital" if moved else "analog")
    d.box(psram, 140, 170, 74, "PSRAM chip", "the echo's sound", kind="digital")
    d.box(cache, 275, 230, 74, "Cache, 32 KB", "copies of what was used last", kind="digital")
    d.wire((flash, 177), (flash, 238), kind="digital" if moved else "analog", arrow=True)
    d.wire((psram, 177), (psram, 238), kind="digital", arrow=True)
    if moved:
        d.box(left + 95, 400, 170, 74, "IRAM", "the busy sound code", kind="analog")
        d.box(left + 305, 400, 170, 74, "Processor core", "makes the sound", kind="plain")
        d.wire((left + 180, 400), (left + 220, 400), kind="analog", arrow=True)
        d.wire((left + 305, 312), (left + 305, 363), kind="digital", arrow=True)
    else:
        d.box(cache, 400, 170, 74, "Processor core", "makes the sound", kind="plain")
        d.wire((cache - 25, 312), (cache - 25, 363), kind="analog", arrow=True)
        d.wire((cache + 25, 312), (cache + 25, 363), kind="digital", arrow=True)


def draw():
    d = Drawing(
        900, 550,
        "Two ways for the program to reach the processor",
        "Left, build 3 with -O2 and LTO: the program from the flash chip and the echo's sound from the PSRAM chip both reach the "
        "processor core through one cache of 32 kilobytes. The echo pushes the program out of the cache and it has "
        "to be fetched again. The slowest block takes 121 percent of its time. Right, build 4 with -O2, LTO and IRAM: the busy sound code "
        "is in IRAM, inside the ESP32, and goes straight to the core. The cache is left for the echo and the rest "
        "of the program. The slowest block takes 63 percent. Measured with silence going in and nothing else running.",
    )
    side(d, 30, "Build 3: the program in flash", "-O2, LTO", False)
    side(d, 470, "Build 4: the busy code in IRAM", "-O2, LTO, IRAM", True)
    d.parts.append(f'<path d="M450,54V516" stroke="{RULE}" stroke-width="2"/>')
    d.text(30, 472, "The echo pushes the program out of the\ncache, so it has to be fetched again.", color=INK)
    d.text(30, 512, "Slowest block: 121 % of its time", bold=True)
    d.text(470, 472, "The busy code has its own way. It is\nalways there and nothing pushes it out.", color=INK)
    d.text(470, 512, "Slowest block: 63 % of its time", bold=True)
    d.text(30, 536, "Measured on the ESP32 of my echo box, with silence going in and nothing else running.", color=SOFT)
    return d
