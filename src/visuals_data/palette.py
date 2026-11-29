"""palette "ink and crimson" and its roles."""

INK = "#111111"
DARK_GREY = "#3a3a3c"
GREY = "#8a8a8e"
LIGHT_GREY = "#cfcfd2"
OFF_WHITE = "#f1f1f2"
CRIMSON = "#a4161a"
DEEP_RED = "#6a040f"
NAVY = "#1d3557"
ORANGE = "#e07a1f"

PALETTE = {
    "ink": INK,
    "dark_grey": DARK_GREY,
    "grey": GREY,
    "light_grey": LIGHT_GREY,
    "off_white": OFF_WHITE,
    "crimson": CRIMSON,
    "deep_red": DEEP_RED,
    "navy": NAVY,
    "orange": ORANGE,
}

# roles
CATEGORICAL = [INK, GREY, CRIMSON, NAVY, DARK_GREY, DEEP_RED]
HIGHLIGHT = ORANGE  # one or two points only, never a regular series
EMPHASIS = CRIMSON  # the item that matters
MUTED = GREY  # everything else
SEQUENTIAL = [LIGHT_GREY, CRIMSON]
DIVERGING = [NAVY, LIGHT_GREY, CRIMSON]
UP = CRIMSON
DOWN = NAVY
NONSIG = LIGHT_GREY
