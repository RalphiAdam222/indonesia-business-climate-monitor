SELECT pillar,
        AVG(LEAST(2, GREATEST(-2, direction * (latest - baseline) / scale))) AS pillar_score,
        COUNT(*) AS n FROM indicators WHERE baseline IS NOT NULL GROUP BY pillar;
