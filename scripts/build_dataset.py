"""Build DuckDB indicator database, run SQL queries, reconcile with pandas."""
import json, sys
from pathlib import Path
import duckdb
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.metrics import composite, indicator_scores, ALT_WEIGHTS

MANUAL, OUT = ROOT / "data" / "manual", ROOT / "outputs"
TABLES = ["indicators", "investment_sectors", "investment_provinces",
          "phk_provinces", "trade_partners", "fiscal", "timeline"]

QUERIES = {
    "01_scorecard": """SELECT pillar, indicator, unit, baseline_period, baseline,
        latest_period, latest, latest - baseline AS change, direction, scale
        FROM indicators ORDER BY pillar, indicator""",
    "02_pillar_index": """SELECT pillar,
        AVG(LEAST(2, GREATEST(-2, direction * (latest - baseline) / scale))) AS pillar_score,
        COUNT(*) AS n FROM indicators WHERE baseline IS NOT NULL GROUP BY pillar""",
    "03_investment_sectors": """SELECT sector, rp_triliun, share_pct,
        rp_triliun / SUM(rp_triliun) OVER () * 100 AS share_of_listed
        FROM investment_sectors ORDER BY rp_triliun DESC""",
    "04_investment_provinces": """SELECT province_source, rp_triliun,
        RANK() OVER (ORDER BY rp_triliun DESC) AS rank
        FROM investment_provinces ORDER BY rp_triliun DESC""",
    "05_phk_provinces": """SELECT province, workers,
        workers * 100.0 / 80801 AS share_pct,
        SUM(workers) OVER (ORDER BY workers DESC) * 100.0 / 80801 AS cum_share_pct
        FROM phk_provinces ORDER BY workers DESC""",
    "06_fiscal": """SELECT component, target_rp_t, realised_jan_nov_2026_rp_t,
        realised_jan_nov_2026_rp_t / target_rp_t * 100 AS pct_of_target
        FROM fiscal ORDER BY pct_of_target DESC NULLS LAST""",
    "07_trade": """SELECT partner, balance_usd_bn,
        CASE WHEN balance_usd_bn >= 0 THEN 'surplus' ELSE 'defisit' END AS position
        FROM trade_partners ORDER BY balance_usd_bn DESC""",
}

def main():
    con = duckdb.connect(str(ROOT / "data" / "climate.duckdb"))
    for t in TABLES:
        con.execute(f"CREATE OR REPLACE TABLE {t} AS SELECT * FROM read_csv_auto('{MANUAL}/{t}.csv', header=true)")
    (OUT / "sql").mkdir(parents=True, exist_ok=True)
    (ROOT / "sql").mkdir(exist_ok=True)
    results = {}
    for name, q in QUERIES.items():
        (ROOT / "sql" / f"{name}.sql").write_text(q + ";\n", encoding="utf-8")
        df = con.execute(q).df()
        df.to_csv(OUT / "sql" / f"{name}.csv", index=False)
        results[name] = df
        print(name, len(df))

    ind = pd.read_csv(MANUAL / "indicators.csv")
    scored = indicator_scores(ind)
    scored.to_csv(OUT / "scorecard.csv", index=False)
    comp, alt = composite(ind), composite(ind, ALT_WEIGHTS)
    comp["pillars"].to_csv(OUT / "pillar_scores.csv", index=False)

    # Reconciliation SQL vs pandas
    sql_pillar = results["02_pillar_index"].set_index("pillar")["pillar_score"]
    pd_pillar = comp["pillars"].set_index("pillar")["pillar_score"]
    max_diff = float((sql_pillar - pd_pillar).abs().max())
    phk_top5_sql = float(results["05_phk_provinces"].head(5)["share_pct"].sum())
    phk_top5_pd = float(pd.read_csv(MANUAL / "phk_provinces.csv").head(5)["workers"].sum() / 80801 * 100)
    summary = {
        "composite_index": comp["index"], "pillar_points": comp["pillar_points"],
        "equal_weight_index": alt["index"],
        "pillars": comp["pillars"].to_dict("records"),
        "sql_vs_pandas_max_pillar_diff": max_diff,
        "phk_top5_share_sql": phk_top5_sql, "phk_top5_share_pandas": phk_top5_pd,
        "n_indicators": int(len(ind)), "n_scored": int(scored["score"].notna().sum()),
    }
    (OUT / "build_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))
    assert max_diff < 1e-9 and abs(phk_top5_sql - phk_top5_pd) < 1e-9

if __name__ == "__main__":
    main()
