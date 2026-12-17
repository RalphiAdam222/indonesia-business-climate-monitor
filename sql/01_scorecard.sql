SELECT pillar, indicator, unit, baseline_period, baseline,
        latest_period, latest, latest - baseline AS change, direction, scale
        FROM indicators ORDER BY pillar, indicator;
