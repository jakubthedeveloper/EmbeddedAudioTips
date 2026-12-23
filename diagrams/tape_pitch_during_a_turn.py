"""How fast the echo is played while TIME changes: a plain glide of the time against a tape.

Calculated from the formulas of DubVoxBox. Both glide in 300 ms to within 1 % (TIME_GLIDE_MS).
Plain: the time D glides and the pitch is 1 - dD/dt. Tape: the speed glides, and the pitch is the
speed now over the speed when the sound was recorded (tasks/T09b-tape-motor.md).
"""

import math

from sketch import KINDS, SOFT, Drawing

TAU = 0.3 / math.log(100)


class Tape:
    """A tape whose speed glides from one delay time to another at t = 0. The heads are 1 apart."""

    def __init__(self, before, after):
        self.old, self.new = 1 / before, 1 / after

    def speed(self, t):
        return self.old if t < 0 else self.new + (self.old - self.new) * math.exp(-t / TAU)

    def place(self, t):
        if t < 0:
            return self.old * t
        return self.new * t + (self.old - self.new) * TAU * (1 - math.exp(-t / TAU))

    def recorded_at(self, t):
        """The moment when the sound that plays at t was recorded."""
        low, high = t - 3, t
        for _ in range(50):
            middle = (low + high) / 2
            if self.place(t) - self.place(middle) > 1:
                low = middle
            else:
                high = middle
        return low

    def pitch(self, t):
        return self.speed(t) / self.speed(self.recorded_at(t))


def plain_pitch(before, after, t):
    return 1 if t < 0 else 1 + (before - after) / TAU * math.exp(-t / TAU)


def draw():
    d = Drawing(
        900, 470,
        "How fast the echo is played while TIME changes",
        "Two charts of the speed of playing during a turn of TIME, where 1 is its own pitch, 2 is an octave up and "
        "below 0 the sound runs backwards. Left, from 600 to 300 ms: when only the time glides, the pitch jumps at "
        "once to 5.6 times and then falls back. With the tape it rises smoothly to 2 times, an octave up, and is back "
        "after about 0.6 seconds. Right, from 300 to 600 ms: when only the time glides, the echo runs backwards for a "
        "tenth of a second, at up to 3.6 times. With the tape it falls smoothly to half, an octave down, and is back "
        "after about 0.9 seconds. Calculated, for a turn that takes no time and a glide of 0.3 seconds in both ways.",
    )
    times = [-0.1 + number / 500 for number in range(551)]
    for left, right, before, after, label in (
        (76, 440, 0.6, 0.3, "Shorter: from 600 to 300 ms"),
        (506, 870, 0.3, 0.6, "Longer: from 300 to 600 ms"),
    ):
        tape = Tape(before, after)
        c = d.chart(left, 108, right, 350, (-0.1, 1.0), (-4, 6))
        d.text(left, 72, label, size=15, bold=True)
        ticks = {-4: "−4", -2: "−2", 0: "0", 1: "1", 2: "2", 4: "4", 6: "6"}
        c.y_axis(ticks, "times its own pitch")
        c.x_axis({0: "turn", 0.3: "0.3 s", 0.6: "0.6 s", 0.9: "0.9 s"})
        c.curve([(t, plain_pitch(before, after, t)) for t in times], kind="digital")
        c.curve([(t, tape.pitch(t)) for t in times], kind="analog")
        if after < before:
            d.text(c.x(0.10), c.y(4.4), "only the time glides", color=SOFT)
            d.text(c.x(0.42), c.y(2.2), "the tape: an octave up", bold=True, color=KINDS["analog"][0])
        else:
            d.text(c.x(0.10), c.y(-2.6), "only the time glides:\nbackwards for 0.1 s", color=SOFT)
            d.text(c.x(0.3), c.y(-0.7), "the tape: an octave down", bold=True, color=KINDS["analog"][0])
    d.text(24, 410, "1 is its own pitch, 2 is an octave up, a half is an octave down. Below 0 the echo runs backwards.")
    d.text(24, 436, "Calculated for a turn that takes no time, with a glide of 0.3 seconds in both ways.", color=SOFT)
    return d
