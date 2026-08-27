"""Carga y decodificación del German Credit Data (UCI).

El fichero original no tiene cabecera y codifica las variables cualitativas como
``A11``, ``A34``, etc. Los diccionarios de abajo salen literalmente de la sección
"Attribute description" de ``data/raw/german.doc``.

Nota sobre la moneda: los umbrales están en DM (Deutsche Mark), la moneda alemana
anterior al euro — el dataset es de la Universität Hamburg de los años 90.
"""

from __future__ import annotations

import pandas as pd

from creditrisk.config import DATA, RAW

#: Nombres de las 20 variables + la etiqueta, en el orden del fichero original.
COLUMN_NAMES = [
    "checking_account_status",
    "duration_months",
    "credit_history",
    "purpose",
    "credit_amount",
    "savings_account",
    "employment_since",
    "installment_rate_pct",
    "personal_status_sex",
    "other_debtors",
    "present_residence_since",
    "property",
    "age",
    "other_installment_plans",
    "housing",
    "existing_credits_count",
    "job",
    "num_dependents",
    "telephone",
    "foreign_worker",
    "target_raw",
]

#: Variables numéricas (7 de 20).
NUMERIC_COLUMNS = [
    "duration_months",
    "credit_amount",
    "installment_rate_pct",
    "present_residence_since",
    "age",
    "existing_credits_count",
    "num_dependents",
]

#: Atributos protegidos bajo ECOA / Reg B: no pueden justificar una denegación.
PROTECTED_COLUMNS = ["personal_status_sex", "foreign_worker"]

CODE_MAPS: dict[str, dict[str, str]] = {
    "checking_account_status": {
        "A11": "< 0 DM",
        "A12": "0-200 DM",
        "A13": ">= 200 DM",
        "A14": "no checking account",
    },
    "credit_history": {
        "A30": "no credits / all paid",
        "A31": "all paid (this bank)",
        "A32": "existing paid duly",
        "A33": "past delay",
        "A34": "critical/other credits",
    },
    "purpose": {
        "A40": "car (new)",
        "A41": "car (used)",
        "A42": "furniture/equipment",
        "A43": "radio/tv",
        "A44": "domestic appliances",
        "A45": "repairs",
        "A46": "education",
        "A47": "vacation",
        "A48": "retraining",
        "A49": "business",
        "A410": "other",
    },
    "savings_account": {
        "A61": "< 100 DM",
        "A62": "100-500 DM",
        "A63": "500-1000 DM",
        "A64": ">= 1000 DM",
        "A65": "unknown/none",
    },
    "employment_since": {
        "A71": "unemployed",
        "A72": "< 1 year",
        "A73": "1-4 years",
        "A74": "4-7 years",
        "A75": ">= 7 years",
    },
    "personal_status_sex": {
        "A91": "male: divorced/separated",
        "A92": "female: div/sep/married",
        "A93": "male: single",
        "A94": "male: married/widowed",
        "A95": "female: single",
    },
    "other_debtors": {"A101": "none", "A102": "co-applicant", "A103": "guarantor"},
    "property": {
        "A121": "real estate",
        "A122": "building society/life insurance",
        "A123": "car/other",
        "A124": "unknown/none",
    },
    "other_installment_plans": {"A141": "bank", "A142": "stores", "A143": "none"},
    "housing": {"A151": "rent", "A152": "own", "A153": "for free"},
    "job": {
        "A171": "unemployed/unskilled non-resident",
        "A172": "unskilled resident",
        "A173": "skilled employee/official",
        "A174": "management/self-employed/highly qualified",
    },
    "telephone": {"A191": "none", "A192": "yes"},
    "foreign_worker": {"A201": "yes", "A202": "no"},
}

RAW_PATH = RAW / "german.data"
PROCESSED_PATH = DATA / "processed_german_credit.csv"


def load_raw() -> pd.DataFrame:
    """Lee ``german.data`` tal cual, con los códigos ``A11``/``A34`` sin decodificar."""
    return pd.read_csv(RAW_PATH, sep=" ", header=None, names=COLUMN_NAMES)


def decode(df: pd.DataFrame) -> pd.DataFrame:
    """Traduce los códigos a texto legible y normaliza la etiqueta.

    La etiqueta original es 1 = good, 2 = bad. Se convierte en dos columnas:
    ``target`` ("good"/"bad", legible) y ``target_bad`` (1 = impago), que es la
    que usan los modelos.
    """
    out = df.copy()
    for col, mapping in CODE_MAPS.items():
        out[col] = out[col].map(mapping)

    out["target"] = out["target_raw"].map({1: "good", 2: "bad"})
    out["target_bad"] = out["target_raw"].map({1: 0, 2: 1})
    return out.drop(columns="target_raw")


def load_german() -> pd.DataFrame:
    """Carga el dataset crudo y lo decodifica. 1000 filas, sin nulos."""
    return decode(load_raw())


def load_processed() -> pd.DataFrame:
    """Lee el CSV decodificado que produce el notebook 00."""
    return pd.read_csv(PROCESSED_PATH)
