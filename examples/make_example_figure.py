"""two panel example figure: volcano plot and pathway bars. writes examples/fig1.{png,svg}
and a copy of the PNG next to the bundled html examples."""

import shutil
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

import visuals_data as vd

HERE = Path(__file__).parent
HTML_DIR = HERE.parent / "src" / "visuals_data" / "html"


def main():
    vd.apply_style()
    rng = np.random.default_rng(0)

    n = 18422
    lfc = rng.normal(0, 0.8, n)
    p = 10 ** -(np.abs(lfc) * rng.uniform(0.5, 3, n))
    neglog = -np.log10(p)
    sig = (np.abs(lfc) > 1) & (p < 0.05)
    colour = np.where(~sig, vd.NONSIG, np.where(lfc > 0, vd.UP, vd.DOWN))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.6), gridspec_kw={"width_ratios": [1.2, 1]})

    ax1.scatter(lfc, neglog, s=3, c=colour, linewidths=0, rasterized=True)
    ax1.set_xlabel("log2 fold change")
    ax1.set_ylabel("-log10 adjusted p")
    ax1.axhline(-np.log10(0.05), color=vd.GREY, lw=0.5, ls=":")
    # label the strongest up and the strongest down gene
    for name, i in [
        ("HSPA1A", np.argmax(np.where(lfc > 0, neglog, -1))),
        ("COL1A1", np.argmax(np.where(lfc < 0, neglog, -1))),
    ]:
        ax1.text(lfc[i], neglog[i] + 0.25, name, fontsize=6, ha="center", va="bottom")
    ax1.set_ylim(0, neglog.max() + 1)
    vd.panel_label(ax1, "a")

    paths = [
        "Protein folding",
        "Response to heat",
        "ECM organisation",
        "Cell adhesion",
        "Apoptosis",
    ]
    counts = [46, 32, 25, 14, 9]
    colours = [vd.CRIMSON] + [vd.INK] * 4
    ax2.barh(paths[::-1], counts[::-1], color=colours[::-1], height=0.65)
    ax2.set_xlabel("genes in pathway")
    ax2.spines["left"].set_visible(False)
    ax2.tick_params(axis="y", length=0)
    vd.panel_label(ax2, "b", dx=-68)

    fig.tight_layout(w_pad=2)
    out = vd.save_figure(fig, HERE / "fig1", width="double")
    shutil.copy(out[0], HTML_DIR / "fig1.png")
    print(*out, sep="\n")


if __name__ == "__main__":
    main()
