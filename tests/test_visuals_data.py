import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import plotly.io as pio
from matplotlib import font_manager as fm

import visuals_data as vd


def test_palette_roles():
    assert vd.CATEGORICAL[0] == vd.INK and vd.CATEGORICAL[2] == vd.CRIMSON
    assert vd.ORANGE not in vd.CATEGORICAL
    assert vd.UP == vd.CRIMSON and vd.DOWN == vd.NAVY


def test_apply_style_registers_fonts_and_rcparams():
    vd.apply_style()
    names = {f.name for f in fm.fontManager.ttflist}
    assert "Atkinson Hyperlegible" in names and "Barlow Condensed" in names
    assert matplotlib.rcParams["font.family"] == ["Atkinson Hyperlegible"]
    assert matplotlib.rcParams["axes.spines.top"] is False
    assert matplotlib.rcParams["svg.fonttype"] == "none"
    assert pio.templates.default == "ink_crimson"


def test_save_figure_sizes_and_text_as_text(tmp_path):
    vd.apply_style()
    fig, ax = plt.subplots(figsize=(4, 3))
    ax.plot([0, 1], [0, 1], label="series")
    ax.legend()
    vd.panel_label(ax, "a")
    png, svg = vd.save_figure(fig, tmp_path / "fig", width="single")
    assert png.exists() and svg.exists()
    assert abs(fig.get_size_inches()[0] - 89 / 25.4) < 1e-6
    assert "Atkinson Hyperlegible" in svg.read_text(encoding="utf-8")


def test_css_and_fonts_ship():
    assert vd.css_path().exists()
    assert len(list(vd.fonts_dir().glob("*.ttf"))) == 6
