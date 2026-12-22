"""Samplotron's start-up before and after commit 969ee3b. The order is from the code; the times are not measured."""

from sketch import SOFT, Drawing

LEFT, SET_UP, STREAM, OPEN, SOUND, RIGHT = 150, 250, 385, 540, 680, 870


def span(d, y, start, end, label, note="", kind="plain"):
    d.box((start + end) / 2, y, end - start - 6, 46, label, note, kind=kind)


def draw():
    d = Drawing(
        900, 440,
        "Keep the door closed until silence is flowing",
        "Two timelines from power-on to the first sound. Before the fix the codec was open long "
        "before any audio data arrived. After the fix the codec stays muted, the audio stream "
        "starts with zeros, and only then is the codec unmuted. The first sound comes last.",
    )
    d.text(24, 76, "Before: open, with nothing to play", bold=True)
    d.text(24, 117, "Codec")
    span(d, 112, LEFT, SET_UP, "asleep")
    span(d, 112, SET_UP, RIGHT, "OPEN", kind="analog")
    d.text(24, 171, "Audio stream")
    span(d, 166, LEFT, SOUND, "nothing")
    span(d, 166, SOUND, RIGHT, "first sound", kind="digital")

    d.text(24, 240, "Now: open only onto silence", bold=True)
    d.text(24, 281, "Codec")
    span(d, 276, LEFT, SET_UP, "asleep")
    span(d, 276, SET_UP, OPEN, "MUTED", "door closed")
    span(d, 276, OPEN, RIGHT, "OPEN", kind="analog")
    d.text(24, 335, "Audio stream")
    span(d, 330, LEFT, STREAM, "nothing")
    span(d, 330, STREAM, SOUND, "zeros", "digital silence", kind="digital")
    span(d, 330, SOUND, RIGHT, "first sound", kind="digital")

    d.wire((LEFT, 376), (RIGHT, 376), arrow=True)
    for x, label in ((LEFT, "power on"), (SET_UP, "codec set up"), (STREAM, "stream starts"),
                     (OPEN, "unmute"), (SOUND, "first sound")):
        d.wire((x, 370), (x, 382))
        d.text(x, 400, label, size=12, anchor="middle")
    d.text(RIGHT, 426, "order only, not to scale", size=12, anchor="end", color=SOFT)
    return d
