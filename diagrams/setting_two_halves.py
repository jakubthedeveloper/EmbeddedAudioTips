"""The two ways to switch off the recording half of the ES8388, and what Samplotron did with each.
Samplotron docs/documentation.md, "Audio Output, Grounding and Power": 0x02 = 0xAA added noise, 0x00 alone removed it,
0x03 = 0xFC stayed. What the bits do: ES8388 datasheet revision 5.0, sections 6.1.3 and 6.1.4."""

from sketch import SOFT, Drawing

PANELS = (
    ("First try: everything for recording is off", "off", "0xAA", "noise", "plain"),
    ("Now: only this one setting is back", "on", "0x00", "no noise", "analog"),
)


def draw():
    d = Drawing(
        900, 452,
        "One setting put back, and the noise was gone",
        "The audio chip of my sampler, an ES8388, drawn twice with its recording half and its playing half. First try: "
        "in the recording half the inputs and converters are off, register 0x03 = 0xFC, and the clock, logic and "
        "reference are off too, register 0x02 = 0xAA. The playing half is on. The result at the output was noise. Now: "
        "the inputs and converters are still off, but the clock, logic and reference are on again, register "
        "0x02 = 0x00. The playing half is on, and there is no noise. Nothing is recorded in either case, and everything else "
        "in the program was the same. Tested on one board.",
    )
    for number, (title, state, value, result, kind) in enumerate(PANELS):
        left = 24 + number * 438
        d.text(left, 74, title, size=15, bold=True)
        d.text(left + 105, 108, "recording half", anchor="middle", color=SOFT)
        d.text(left + 105, 126, "(nothing is recorded)", anchor="middle", color=SOFT)
        d.text(left + 322, 108, "playing half", anchor="middle", color=SOFT)
        d.box(left + 105, 184, 210, 82, "inputs, converters", "0x03 = 0xFC\noff", kind="digital")
        d.box(left + 105, 290, 210, 82, "clock, logic, reference", f"0x02 = {value}\n{state}",
              kind="analog" if state == "on" else "digital")
        d.box(left + 322, 184, 142, 82, "sound out", "on", kind="plain")
        d.wire((left + 322, 225), (left + 322, 262), arrow=True)
        d.box(left + 322, 290, 142, 56, result, kind=kind)
    d.wire((443, 60), (443, 346), kind="digital")
    d.text(24, 386, "Everything else in the program was the same in both. Tested on one board.")
    d.text(24, 410, "The chip is an ES8388. 0x02 and 0x03 are two of its registers, the places where its settings live.",
           color=SOFT)
    return d
