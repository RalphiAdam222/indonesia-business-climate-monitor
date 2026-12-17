"""Composite Business Climate Index construction.

Analytical construct, NOT an official statistic. Each indicator score is the
direction-adjusted change from its baseline divided by a published scale,
clipped to [-2, 2]. Pillar score = mean of its indicator scores. Headline =
weighted mean of pillar scores, rebased so baseline = 100 and 1 pillar point
= 5 index points. Indicators without a numeric baseline (pajak) are shown in
the scorecard but excluded from the index.
"""
import numpy as np
import pandas as pd

PILLAR_WEIGHTS = {
    "Pertumbuhan & permintaan": 0.25,
    "Investasi & industri": 0.20,
    "Konsumen & pasar kerja": 0.25,
    "Pembiayaan & eksternal": 0.20,
    "Fiskal & kebijakan": 0.10,
}
ALT_WEIGHTS = {k: 0.20 for k in PILLAR_WEIGHTS}  # equal-weight sensitivity


def indicator_scores(df: pd.DataFrame) -> pd.DataFrame:
    d = df.copy()
    d["baseline"] = pd.to_numeric(d["baseline"], errors="coerce")
    d["latest"] = pd.to_numeric(d["latest"], errors="coerce")
    d["change"] = d["latest"] - d["baseline"]
    d["score"] = (d["direction"] * d["change"] / d["scale"]).clip(-2, 2)
    d.loc[d["baseline"].isna(), "score"] = np.nan
    return d


def pillar_scores(df: pd.DataFrame) -> pd.DataFrame:
    d = indicator_scores(df)
    g = d.groupby("pillar").agg(pillar_score=("score", "mean"),
                                n_indicators=("score", "count")).reset_index()
    return g


def composite(df: pd.DataFrame, weights: dict | None = None) -> dict:
    weights = weights or PILLAR_WEIGHTS
    p = pillar_scores(df).set_index("pillar")
    total_w = sum(weights[k] for k in p.index)
    weighted = sum(p.loc[k, "pillar_score"] * weights[k] for k in p.index) / total_w
    return {"pillar_points": float(weighted), "index": 100 + 5 * float(weighted),
            "pillars": p.reset_index()}
