import sys
from pathlib import Path
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.metrics import composite, indicator_scores, ALT_WEIGHTS

ind = pd.read_csv(ROOT / "data/manual/indicators.csv")

def test_all_indicators_sourced():
    assert ind["source_url"].str.startswith("http").all()
    assert (ind["access_date"] == "2026-12-17").all()

def test_direction_signs():
    s = indicator_scores(ind).set_index("indicator_id")["score"]
    assert s["pdb_yoy"] > 0 and s["pmi"] > 0          # growth up = positive
    assert s["kurs"] < 0 and s["bi_rate"] < 0          # weaker rupiah / higher rate = negative
    assert s["tpt"] > 0                                # unemployment down = positive
    assert s["inflasi"] < 0

def test_scores_clipped():
    assert indicator_scores(ind)["score"].dropna().between(-2, 2).all()

def test_missing_baseline_excluded():
    s = indicator_scores(ind).set_index("indicator_id")["score"]
    assert pd.isna(s["pajak"]) and pd.isna(s["investasi_target"])

def test_composite_and_sensitivity():
    c, a = composite(ind), composite(ind, ALT_WEIGHTS)
    assert 95 < c["index"] < 110
    assert abs(c["index"] - a["index"]) < 1.0  # robust to weights

def test_phk_top5_share():
    phk = pd.read_csv(ROOT / "data/manual/phk_provinces.csv")
    assert phk.head(5)["workers"].sum() / 80801 == pytest.approx(0.594, abs=0.01)

def test_fiscal_pnbp_above_target():
    fis = pd.read_csv(ROOT / "data/manual/fiscal.csv").set_index("component")
    assert fis.loc["PNBP", "realised_jan_nov_2026_rp_t"] > fis.loc["PNBP", "target_rp_t"]
