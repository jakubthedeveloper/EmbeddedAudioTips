"""A knob that nobody touches: the readings, a filter alone, and the two ways of holding still.

Calculated with the formulas and values of RudeBox src/synth_control_input.cpp and
include/app_config.h, and of DubVoxBox lib/fx_core/src/controls/knob_conditioner.cpp and
lib/fx_core/src/fx_config.h. The readings are random, one step up or down at most, which is
the spread measured in DubVoxBox (docs/device/stage-2.md, "Knobs at rest").
"""

import math
import random

from sketch import SOFT, Drawing

RUDEBOX_READING_MS = 256 / 44100 * 1000  # once per audio block
DUBVOXBOX_READING_MS = 10


class RudeBox:
    """A filter, then a wait for two steps. The result is in steps, 0 to 255."""

    def __init__(self):
        self.filtered = self.used = None

    def next(self, reading):
        if self.filtered is None:
            self.filtered = self.used = float(reading)
        else:
            self.filtered += 0.12 * (reading - self.filtered)
            if abs(self.filtered - self.used) >= 2:
                self.used = self.filtered
        return self.used


class DubVoxBox:
    """A value dragged one step behind the reading, then a filter. The result is 0 to 1."""

    KEEP = math.exp(-math.log(100) * DUBVOXBOX_READING_MS / 160)

    def __init__(self):
        self.held = None

    def next(self, reading):
        if self.held is None:
            self.held = float(reading)
            self.used = self.position()
            return self.used
        if reading > self.held + 1:
            self.held = reading - 1.0
        elif reading < self.held - 1:
            self.held = reading + 1.0
        position = self.position()
        self.used = position + (self.used - position) * self.KEEP
        if abs(self.used - position) < 1e-6:
            self.used = position
        return self.used

    def position(self):
        return min(1.0, max(0.0, (self.held - 1) / 253))


def stairs(values, width=1.0):
    """Each value holds until the next one arrives."""
    points = []
    for number, value in enumerate(values):
        points += [(number * width, value), ((number + 1) * width, value)]
    return points


def draw():
    chance = random.Random(25)
    readings = [128 + int(chance.random() * 3) - 1 for _ in range(300)]
    rude, dub = RudeBox(), DubVoxBox()
    filtered, rude_used, dub_used = [], [], []
    for reading in readings:
        rude_used.append(rude.next(reading))
        filtered.append(rude.filtered)
        dub_used.append(1 + 253 * dub.next(reading))
    # The last 100, long after both have come to rest.
    readings, filtered, rude_used, dub_used = (v[200:] for v in (readings, filtered, rude_used, dub_used))
    if len(set(rude_used)) != 1 or len(set(dub_used)) != 1 or abs(rude_used[0] - dub_used[0]) > 0.01:
        raise ValueError("one line stands for both boxes, so both must stand still at the same place")
    if max(abs(value - 128) for value in filtered) >= 0.5:
        raise ValueError("the description says less than half a step")

    d = Drawing(
        900, 516,
        "Nobody touches the knob: 100 readings in a row",
        "Three charts with the same scale, from step 126 to step 130 of the converter. Top: the "
        "readings jump at random between 127, 128 and 129. Middle: after RudeBox's filter alone the "
        "value still wanders, by less than half a step to each side. Bottom: with a dead zone added "
        "the value is a flat line, in RudeBox and in DubVoxBox. Calculated with the formulas of both "
        "boxes. The readings are made up, with the same spread as measured in DubVoxBox.",
    )
    lanes = (
        (84, "The readings", readings, "digital"),
        (214, "Filter alone (RudeBox's): smaller, but it still moves", filtered, "plain"),
        (344, "Filter and dead zone, in both boxes: it stands still", dub_used, "analog"),
    )
    for top, label, values, kind in lanes:
        c = d.chart(70, top, 860, top + 84, (0, 100), (126, 130))
        c.y_axis({127: "127", 128: "128", 129: "129"}, "")
        d.text(70, top - 6, label, size=15, bold=True)
        c.curve(stairs(values), kind=kind)
    c.x_axis({0: "0", 25: "25", 50: "50", 75: "75", 100: "100"}, "readings, one after another")
    d.text(24, 498, "Calculated. The readings are made up, with the spread measured in DubVoxBox: "
                    "one step up or down.", color=SOFT)
    return d
