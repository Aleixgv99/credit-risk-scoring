"""Rutas y constantes compartidas.

Los notebooks importan de aquí en vez de usar rutas relativas tipo ``"../data/..."``,
que se rompen en cuanto el notebook se ejecuta desde otro directorio (pytest,
nbmake, Quarto).

Los datasets grandes (Lending Club, Freddie Mac) pueden vivir fuera del repo:

    export CREDITRISK_DATA=~/credit-risk-data
"""

from __future__ import annotations

import os
from pathlib import Path

# src/creditrisk/config.py -> src/creditrisk -> src -> raíz del repo
ROOT = Path(__file__).resolve().parents[2]

DATA = Path(os.getenv("CREDITRISK_DATA", ROOT / "data"))
RAW = DATA / "raw"
SAMPLES = DATA / "samples"

MODELS = Path(os.getenv("CREDITRISK_MODELS", ROOT / "models"))
ARTIFACTS = ROOT / "artifacts"
NOTEBOOKS = ROOT / "notebooks"

#: Semilla única para todo el proyecto. Cambiarla mueve las cifras publicadas.
RANDOM_STATE = 42

#: Matriz de costes documentada en el German Credit original (german.doc, §8):
#: aprobar a un mal pagador cuesta 5 veces más que rechazar a uno bueno.
COST_FALSE_NEGATIVE = 5  # real bad, predicho good
COST_FALSE_POSITIVE = 1  # real good, predicho bad


def ensure_dirs() -> None:
    """Crea los directorios de salida que no se versionan."""
    for path in (MODELS, ARTIFACTS, SAMPLES):
        path.mkdir(parents=True, exist_ok=True)
