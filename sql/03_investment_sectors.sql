SELECT sector, rp_triliun, share_pct,
        rp_triliun / SUM(rp_triliun) OVER () * 100 AS share_of_listed
        FROM investment_sectors ORDER BY rp_triliun DESC;
