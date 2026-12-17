SELECT province, workers,
        workers * 100.0 / 80801 AS share_pct,
        SUM(workers) OVER (ORDER BY workers DESC) * 100.0 / 80801 AS cum_share_pct
        FROM phk_provinces ORDER BY workers DESC;
