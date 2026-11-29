"""plotly template matching the matplotlib style."""

import plotly.graph_objects as go
import plotly.io as pio

from . import palette as p

TEMPLATE_NAME = "ink_crimson"
BODY_FONT = "Atkinson Hyperlegible, Arial, sans-serif"
HEADING_FONT = "Barlow Condensed, Arial Narrow, sans-serif"

_axis = {
    "showline": True,
    "linecolor": p.INK,
    "linewidth": 1,
    "ticks": "outside",
    "tickcolor": p.INK,
    "ticklen": 4,
    "showgrid": False,
    "zeroline": False,
    "title_font": {"size": 12, "color": p.INK},
    "tickfont": {"size": 11, "color": p.INK},
}

TEMPLATE = go.layout.Template(
    layout=go.Layout(
        font={"family": BODY_FONT, "size": 12, "color": p.INK},
        title={
            "font": {"family": HEADING_FONT, "size": 18, "color": p.INK},
            "x": 0,
            "xanchor": "left",
        },
        paper_bgcolor="white",
        plot_bgcolor="white",
        colorway=p.CATEGORICAL,
        colorscale={
            "sequential": [[0, p.LIGHT_GREY], [1, p.CRIMSON]],
            "sequentialminus": [[0, p.LIGHT_GREY], [1, p.NAVY]],
            "diverging": [[0, p.NAVY], [0.5, p.LIGHT_GREY], [1, p.CRIMSON]],
        },
        xaxis=_axis,
        yaxis=_axis,
        legend={"bgcolor": "rgba(0,0,0,0)", "borderwidth": 0, "font": {"size": 11}},
        margin={"l": 60, "r": 20, "t": 40, "b": 50},
        hoverlabel={"font": {"family": BODY_FONT}},
    ),
    data={
        "bar": [go.Bar(marker={"line": {"width": 0}})],
        "scatter": [go.Scatter(marker={"size": 6, "line": {"width": 0}}, line={"width": 1.5})],
    },
)


def register(set_default=True):
    """register the template with plotly and, by default, make it the default."""
    pio.templates[TEMPLATE_NAME] = TEMPLATE
    if set_default:
        pio.templates.default = TEMPLATE_NAME
    return TEMPLATE
