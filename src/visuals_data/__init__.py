"""visuals-data: the ink and crimson house style for figures, pages and reports."""

from .palette import (  # noqa: F401
    CATEGORICAL,
    CRIMSON,
    DARK_GREY,
    DEEP_RED,
    DIVERGING,
    DOWN,
    EMPHASIS,
    GREY,
    HIGHLIGHT,
    INK,
    LIGHT_GREY,
    MUTED,
    NAVY,
    NONSIG,
    OFF_WHITE,
    ORANGE,
    PALETTE,
    SEQUENTIAL,
    UP,
)
from .style import (  # noqa: F401
    BODY_FONT,
    DIVERGING_CMAP,
    HEADING_FONT,
    HEADING_WEIGHT,
    SEQUENTIAL_CMAP,
    apply_style,
    css_path,
    fonts_dir,
    panel_label,
    register_fonts,
    save_figure,
)

__version__ = "1.0.2"
