"""Las cifras que aparecen en los posts son aserciones.

Has publicado que el AUC de la baseline es 0.803 y que la regresión logística
gana al gradient boosting. Cuando scikit-learn cambie un default dentro de seis
meses, quien debe avisarte es este test — no un lector.

Reentrena desde cero (no lee `models/`, que no se versiona) para que el test
funcione en CI sobre un clon limpio.
"""

from __future__ import annotations

import numpy as np
import pytest
from scipy.stats import ks_2samp
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from creditrisk.config import COST_FALSE_NEGATIVE, COST_FALSE_POSITIVE, RANDOM_STATE
from creditrisk.data.german import load_german


@pytest.fixture(scope="module")
def baseline():
    """Reproduce exactamente el pipeline de la Semana 1."""
    df = load_german()
    y = df["target_bad"]
    X = df.drop(columns=["target", "target_bad"])

    numeric = X.select_dtypes(include="number").columns.tolist()
    categorical = X.select_dtypes(exclude="number").columns.tolist()

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, stratify=y, random_state=RANDOM_STATE
    )

    model = Pipeline(
        [
            (
                "preprocess",
                ColumnTransformer(
                    [
                        ("num", StandardScaler(), numeric),
                        (
                            "cat",
                            OneHotEncoder(drop="if_binary", handle_unknown="ignore"),
                            categorical,
                        ),
                    ]
                ),
            ),
            ("model", LogisticRegression(max_iter=1000, random_state=RANDOM_STATE)),
        ]
    )
    model.fit(X_train, y_train)
    return np.asarray(y_test), model.predict_proba(X_test)[:, 1]


def test_dataset_shape():
    """1000 solicitantes, 20 variables, sin nulos, 70/30."""
    df = load_german()
    assert df.shape == (1000, 22)  # 20 variables + target + target_bad
    assert df.isna().sum().sum() == 0
    assert df["target"].value_counts().to_dict() == {"good": 700, "bad": 300}


def test_baseline_auc(baseline):
    """Semana 1: AUC 0.803."""
    y_test, proba = baseline
    assert roc_auc_score(y_test, proba) == pytest.approx(0.803, abs=0.003)


def test_baseline_ks(baseline):
    """Semana 2: KS 0.522."""
    y_test, proba = baseline
    ks = ks_2samp(proba[y_test == 1], proba[y_test == 0]).statistic
    assert ks == pytest.approx(0.522, abs=0.005)


def test_cost_optimal_threshold(baseline):
    """Semana 2: mover el umbral de 0.5 a 0.25 baja el coste de 193 a 123."""
    y_test, proba = baseline

    def cost(threshold: float) -> int:
        pred = (proba >= threshold).astype(int)
        fn = int(((pred == 0) & (y_test == 1)).sum())
        fp = int(((pred == 1) & (y_test == 0)).sum())
        return COST_FALSE_NEGATIVE * fn + COST_FALSE_POSITIVE * fp

    thresholds = np.linspace(0.01, 0.99, 99)
    costs = np.array([cost(t) for t in thresholds])
    best = int(np.argmin(costs))

    assert cost(0.5) == pytest.approx(193, abs=2)
    assert costs[best] == pytest.approx(123, abs=2)
    assert thresholds[best] == pytest.approx(0.25, abs=0.02)


@pytest.mark.slow
def test_logreg_beats_boosting(baseline):
    """Semana 3: el resultado incómodo que se publicó tal cual.

    Marcado `slow` porque necesita lightgbm/xgboost (extra `boosting`, y libomp
    en macOS), que no están en el install base.
    """
    lgbm = pytest.importorskip("lightgbm")
    xgboost = pytest.importorskip("xgboost")

    y_test, proba_baseline = baseline
    auc_baseline = roc_auc_score(y_test, proba_baseline)

    df = load_german()
    y = df["target_bad"]
    X = df.drop(columns=["target", "target_bad"])
    for col in X.select_dtypes(exclude="number").columns:
        X[col] = X[col].astype("category")

    X_train, X_test, y_train, _ = train_test_split(
        X, y, test_size=0.25, stratify=y, random_state=RANDOM_STATE
    )
    X_tr, X_val, y_tr, y_val = train_test_split(
        X_train, y_train, test_size=0.2, stratify=y_train, random_state=RANDOM_STATE
    )

    m1 = lgbm.LGBMClassifier(
        n_estimators=500,
        learning_rate=0.03,
        num_leaves=15,
        min_child_samples=20,
        random_state=RANDOM_STATE,
        verbose=-1,
    )
    m1.fit(
        X_tr, y_tr, eval_set=[(X_val, y_val)], callbacks=[lgbm.early_stopping(30, verbose=False)]
    )

    m2 = xgboost.XGBClassifier(
        n_estimators=500,
        learning_rate=0.03,
        max_depth=3,
        min_child_weight=5,
        tree_method="hist",
        enable_categorical=True,
        eval_metric="auc",
        early_stopping_rounds=30,
        random_state=RANDOM_STATE,
    )
    m2.fit(X_tr, y_tr, eval_set=[(X_val, y_val)], verbose=False)

    auc_lgbm = roc_auc_score(y_test, m1.predict_proba(X_test)[:, 1])
    auc_xgb = roc_auc_score(y_test, m2.predict_proba(X_test)[:, 1])

    assert auc_baseline > auc_lgbm, f"logística {auc_baseline:.3f} vs LightGBM {auc_lgbm:.3f}"
    assert auc_baseline > auc_xgb, f"logística {auc_baseline:.3f} vs XGBoost {auc_xgb:.3f}"
