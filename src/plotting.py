"""Shared plotting style: navy/teal/amber/coral, no party colours."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY, TEAL, AMBER, CORAL, GREY = "#173A5E", "#0E7C7B", "#E8A13A", "#C8503C", "#6B7A8D"
PALETTE = [NAVY, TEAL, AMBER, CORAL, GREY]

plt.rcParams.update({
    "figure.facecolor": "white", "axes.facecolor": "white",
    "font.family": "DejaVu Sans", "axes.edgecolor": "#B9C4D0",
    "axes.grid": True, "grid.color": "#E3EAF1", "grid.linewidth": 0.7,
    "axes.titlesize": 13, "axes.titleweight": "bold", "axes.labelsize": 10,
    "xtick.labelsize": 9, "ytick.labelsize": 9,
})

def clean(ax):
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    return ax

def footer(fig, text):
    fig.text(0.01, 0.005, text, fontsize=7.5, color=GREY, ha="left", va="bottom", wrap=True)
