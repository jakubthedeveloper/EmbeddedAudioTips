"""What 7.74 ms does to a row of echoes, and how far sound travels in that time. Calculated.

7.74 ms: docs/device/stage-2.md of DubVoxBox, Latency (measured). The feedback runs inside the program
(lib/fx_core/src/effects/tape_delay.cpp), so the distance between two repeats has no extra delay in it.
Speed of sound: 343 m/s, air at 20 degrees C.
"""

from sketch import INK, KINDS, SOFT, Drawing

LATE_MS = 7.74
TIME_MS = 300
METERS = LATE_MS / 1000 * 343


def draw():
    d = Drawing(
        900, 470,
        "The whole row of echoes moves, but its rhythm stays",
        "Calculated for an echo set to 300 milliseconds, drawn to scale. The voice comes at 0. The repeats are "
        "expected at 300, 600 and 900 and come at 307.74, 607.74 and 907.74, a hair to the right of the "
        "dashed lines. From one repeat to the next it is still 300. Below: in 7.74 milliseconds sound travels 2.7 meters "
        "in air, so the echo is as late as if its loudspeaker stood 2.7 meters further away from your ears.",
    )
    left, scale, base = 60, 0.75, 232
    d.wire((left - 20, base), (872, base))

    def bar(x, height, kind):
        d.parts.append(f'<path d="M{x:.1f},{base}V{base - height}" stroke="{KINDS[kind][0]}" stroke-width="5"/>')

    bar(left, 130, "plain")
    d.text(left + 10, 112, "the voice,", bold=True)
    d.text(left + 10, 130, "analog, on time")
    for number, height in ((1, 100), (2, 72), (3, 50)):
        planned = left + number * TIME_MS * scale
        heard = planned + LATE_MS * scale
        d.wire((planned, base + 8), (planned, 92), kind="digital")
        bar(heard, height, "analog")
        d.text(planned, base + 26, f"{number * TIME_MS} ms", anchor="middle", color=SOFT)
        d.text(heard + 12, base - height + 14, f"comes at {number * TIME_MS + LATE_MS:.2f}")
    for number in (1, 2):
        start = left + (number * TIME_MS + LATE_MS) * scale
        end = start + TIME_MS * scale
        d.wire(((start + end) / 2, 276), (start + 2, 276), kind="analog", arrow=True)
        d.wire(((start + end) / 2, 276), (end - 2, 276), kind="analog", arrow=True)
        d.text((start + end) / 2, 296, "300 ms, as set", anchor="middle")
    d.text(24, 66, "An echo set to 300 ms, to scale. Dashed: where the repeats should be. Blue: where they come.", color=SOFT)

    d.text(24, 338, "The same 7.74 ms in the air", size=15, bold=True)
    d.box(85, 390, 110, 46, "your ears")
    d.box(280, 390, 130, 46, "loudspeaker")
    d.wire((215, 390), (140, 390), arrow=True)
    d.box(760, 390, 210, 46, "the same one", f"{METERS:.1f} m further away", kind="analog")
    d.wire((655, 390), (345, 390), kind="analog", arrow=True)
    d.text(500, 378, f"{METERS:.1f} m more take 7.74 ms more", anchor="middle")
    d.text(24, 452, "Calculated from the measured 7.74 ms, without the slight tape wobble of my echo. Sound: 343 m a second.", color=INK)
    return d
