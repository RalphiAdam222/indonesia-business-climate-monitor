SELECT partner, balance_usd_bn,
        CASE WHEN balance_usd_bn >= 0 THEN 'surplus' ELSE 'defisit' END AS position
        FROM trade_partners ORDER BY balance_usd_bn DESC;
