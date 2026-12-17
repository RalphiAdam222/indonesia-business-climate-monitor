SELECT province_source, rp_triliun,
        RANK() OVER (ORDER BY rp_triliun DESC) AS rank
        FROM investment_provinces ORDER BY rp_triliun DESC;
