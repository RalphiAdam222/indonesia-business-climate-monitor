SELECT component, target_rp_t, realised_jan_nov_2026_rp_t,
        realised_jan_nov_2026_rp_t / target_rp_t * 100 AS pct_of_target
        FROM fiscal ORDER BY pct_of_target DESC NULLS LAST;
