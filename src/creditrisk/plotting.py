"""Estilo visual común a todos los notebooks."""

from __future__ import annotations

import matplotlib.pyplot as plt
import seaborn as sns

#: Azul = empuja hacia buen pagador, rojo = hacia impago. Constante en todo el curso.
GOOD = "#4C72B0"
BAD = "#C44E52"
NEUTRAL = "#55A868"
ACCENT = "#DD8452"


def set_theme() -> None:
    """Aplica el tema de seaborn del proyecto."""
    sns.set_theme(style="whitegrid")
    plt.rcParams["figure.dpi"] = 110
    plt.rcParams["savefig.bbox"] = "tight"
