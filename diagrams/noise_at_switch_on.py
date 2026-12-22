"""Samplotron's start-up before and after commit 969ee3b. The order is from the code; the times are not measured."""

from sketch import SOFT, Drawing

LEFT, SET_UP, STREAM, OPEN, SOUND, RIGHT = 150, 250, 385, 540, 680, 870


def span(d, y, start, end, label, note="", kind="plain"):
    d.box((start + end) / 2, y, end - start - 6, 46, label, note, kind=kind)


def draw():
    d = Drawing(
        900, 546,
        "Keep the door closed until silence is flowing",
        "Two timelines from power-on to the first sound. Before the fix the codec was open long "
        "before any audio data arrived. After the fix the codec stays muted, the audio stream "
        "starts with zeros, and only then is the codec unmuted. The speaker amplifier goes on after that, and the first sound comes last.",
    )
    d.text(24, 76, "Before: open, with nothing to play", size=15, bold=True)
    d.text(24, 117, "Codec")
    span(d, 112, LEFT, SET_UP, "asleep")
    span(d, 112, SET_UP, RIGHT, "OPEN", kind="analog")
    d.text(24, 171, "Audio stream")
    span(d, 166, LEFT, SOUND, "nothing")
    span(d, 166, SOUND, RIGHT, "first sound", kind="digital")
    d.text(24, 225, "Speaker amp")
    span(d, 220, LEFT, SET_UP, "off")
    span(d, 220, SET_UP, RIGHT, "ON", kind="analog")

    d.text(24, 290, "Now: open only onto silence", size=15, bold=True)
    d.text(24, 331, "Codec")
    span(d, 326, LEFT, SET_UP, "asleep")
    span(d, 326, SET_UP, OPEN, "MUTED", "door closed")
    span(d, 326, OPEN, RIGHT, "OPEN", kind="analog")
    d.text(24, 385, "Audio stream")
    span(d, 380, LEFT, STREAM, "nothing")
    span(d, 380, STREAM, SOUND, "zeros", "digital silence", kind="digital")
    span(d, 380, SOUND, RIGHT, "first sound", kind="digital")
    d.text(24, 439, "Speaker amp")
    span(d, 434, LEFT, OPEN + 25, "off")
    span(d, 434, OPEN + 25, RIGHT, "ON", "only if you use a speaker", kind="analog")

    d.wire((LEFT, 480), (RIGHT, 480), arrow=True)
    for x, label in ((LEFT, "power on"), (SET_UP, "codec set up"), (STREAM, "stream starts"),
                     (OPEN, "unmute"), (SOUND, "first sound")):
        d.wire((x, 474), (x, 486))
        d.text(x, 506, label, size=15, anchor="middle")
    d.text(RIGHT, 532, "order only, not to scale", size=14, anchor="end", color=SOFT)
    return d
