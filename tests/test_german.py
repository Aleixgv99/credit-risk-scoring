"""Contrato del módulo de carga de German Credit."""

from __future__ import annotations

import pandas as pd
import pytest

from creditrisk.data.german import (
    CODE_MAPS,
    COLUMN_NAMES,
    NUMERIC_COLUMNS,
    PROTECTED_COLUMNS,
    load_german,
    load_processed,
    load_raw,
)


def test_column_names_completas():
    """20 variables + la etiqueta cruda."""
    assert len(COLUMN_NAMES) == 21
    assert COLUMN_NAMES[-1] == "target_raw"


def test_code_maps_cubren_las_categoricas():
    """13 cualitativas según german.doc, y ninguna es numérica."""
    assert len(CODE_MAPS) == 13
    assert not set(CODE_MAPS) & set(NUMERIC_COLUMNS)
    assert set(CODE_MAPS) <= set(COLUMN_NAMES)


def test_decodificacion_sin_codigos_sueltos():
    """Ningún valor debe quedar como 'A11' — eso sería un mapping incompleto."""
    df = load_german()
    for col in CODE_MAPS:
        assert df[col].notna().all(), f"{col} tiene valores sin decodificar"
        assert not df[col].astype(str).str.fullmatch(r"A\d+").any()


def test_target_coherente():
    """1 = good -> target_bad 0; 2 = bad -> target_bad 1."""
    raw, df = load_raw(), load_german()
    assert (df.loc[raw["target_raw"] == 1, "target_bad"] == 0).all()
    assert (df.loc[raw["target_raw"] == 2, "target_bad"] == 1).all()
    assert df["target_bad"].mean() == pytest.approx(0.30)


def test_atributos_protegidos_existen():
    """ECOA: estas columnas no pueden justificar una denegación (notebook 05)."""
    df = load_german()
    assert set(PROTECTED_COLUMNS) <= set(df.columns)


def test_modulo_reproduce_el_csv_publicado():
    """load_german() debe dar exactamente lo que el notebook 00 guardó en disco."""
    pd.testing.assert_frame_equal(
        load_german().reset_index(drop=True),
        load_processed().reset_index(drop=True),
    )
