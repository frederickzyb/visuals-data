"""matplotlib side of the house style: fonts, rcParams, panel letters, journal export."""

from pathlib import Path

import matplotlib as mpl
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap

from . import palette as p

PKG_DIR = Path(__file__).parent
FONT_DIR = PKG_DIR / "fonts"
BODY_FONT = "Atkinson Hyperlegible"
HEADING_FONT = "Barlow Condensed"
HEADING_WEIGHT = 600

MM = 1 / 25.4
WIDTHS_MM = {"single": 89, "double": 183}

SEQUENTIAL_CMAP = LinearSegmentedColormap.from_list("ink_crimson_seq", p.SEQUENTIAL)
DIVERGING_CMAP = LinearSegmentedColormap.from_list("ink_crimson_div", p.DIVERGING)


def register_fonts():
    """add the bundled fonts to matplotlib. safe to call more than once."""
    for f in FONT_DIR.glob("*.ttf"):
        font_manager.fontManager.addfont(str(f))


def apply_style():
    """apply the house style to matplotlib (seaborn inherits it) and plotly."""
    register_fonts()
    for cmap in (SEQUENTIAL_CMAP, DIVERGING_CMAP):
        if cmap.name not in mpl.colormaps:
            mpl.colormaps.register(cmap)
    mpl.rcParams.update(
        {
            "font.family": BODY_FONT,
            "font.size": 7,
            "axes.titlesize": 7,
            "axes.labelsize": 7,
            "xtick.labelsize": 6,
            "ytick.labelsize": 6,
            "legend.fontsize": 6,
            "figure.titlesize": 7,
            "text.color": p.INK,
            "axes.labelcolor": p.INK,
            "axes.edgecolor": p.INK,
            "axes.linewidth": 0.6,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": False,
            "axes.prop_cycle": mpl.cycler(color=p.CATEGORICAL),
            "axes.facecolor": "white",
            "figure.facecolor": "white",
            "figure.dpi": 150,
            "savefig.dpi": 300,
            "savefig.facecolor": "white",
            "xtick.direction": "out",
            "ytick.direction": "out",
            "xtick.major.width": 0.6,
            "ytick.major.width": 0.6,
            "xtick.major.size": 2.5,
            "ytick.major.size": 2.5,
            "xtick.color": p.INK,
            "ytick.color": p.INK,
            "lines.linewidth": 1.0,
            "lines.markersize": 3,
            "patch.linewidth": 0.6,
            "legend.frameon": False,
            "legend.handlelength": 1.0,
            "legend.handleheight": 1.0,
            "image.cmap": SEQUENTIAL_CMAP.name,
            "svg.fonttype": "none",
            "pdf.fonttype": 42,
        }
    )
    try:
        from .plotly_template import register as _register_plotly

        _register_plotly()
    except ImportError:
        pass


def panel_label(ax, letter, dx=-28, dy=2):
    """lowercase panel letter at the top left of a panel. dx, dy are offsets in points."""
    return ax.annotate(
        letter.lower(),
        xy=(0, 1),
        xycoords="axes fraction",
        xytext=(dx, dy),
        textcoords="offset points",
        ha="left",
        va="bottom",
        fontsize=8,
        fontfamily=HEADING_FONT,
        fontweight=HEADING_WEIGHT,
        color=p.INK,
        annotation_clip=False,
    )


def save_figure(fig, path, width="single", dpi=300):
    """save PNG and SVG at journal width (single 89 mm, double 183 mm), keeping the aspect ratio.

    path may carry any suffix. both <stem>.png and <stem>.svg are written and returned.
    """
    w_in = WIDTHS_MM[width] * MM
    cur_w, cur_h = fig.get_size_inches()
    fig.set_size_inches(w_in, w_in * cur_h / cur_w)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    out = [path.with_suffix(".png"), path.with_suffix(".svg")]
    # the tight bbox trims white margins, so files come out a few mm under column width
    for o in out:
        fig.savefig(o, dpi=dpi, bbox_inches="tight", pad_inches=0.02)
    return out


def css_path():
    """path to the house style CSS."""
    return PKG_DIR / "style.css"


def fonts_dir():
    """directory holding the bundled TTF files."""
    return FONT_DIR
