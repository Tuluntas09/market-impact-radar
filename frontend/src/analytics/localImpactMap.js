const SECTORS = {
  XU100:"Broad market", XBANK:"Banking", GARAN:"Banking", AKBNK:"Banking",
  THYAO:"Transportation", AAPL:"Technology", TSLA:"Automotive",
};

function breakdown(records, value, key) {
  const counts = new Map();
  for (const record of records) {
    const label = value(record);
    if (label) counts.set(label, (counts.get(label) ?? 0) + 1);
  }
  return [...counts].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).map(([label, impact_count]) => ({[key]:label,impact_count}));
}

export function buildLocalImpactMap(data, filters = {}, limit = 10) {
  const assetIndex = new Map(data.assets.map((asset) => [asset.symbol, asset]));
  const records = data.news.flatMap((news, newsOrder) => news.impacts.map((impact) => ({
    news, newsOrder, impact, asset:assetIndex.get(impact.assetSymbol),
  }))).filter(({impact, asset}) =>
    (!filters.asset_type || asset?.asset_type === filters.asset_type)
    && (!filters.relation_type || impact.relation === filters.relation_type)
    && (!filters.confidence || impact.confidence === filters.confidence)
    && (!filters.asset_symbol || impact.assetSymbol === filters.asset_symbol));

  const byAsset = new Map();
  const byNews = new Map();
  for (const record of records) {
    if (!byAsset.has(record.impact.assetSymbol)) byAsset.set(record.impact.assetSymbol, []);
    byAsset.get(record.impact.assetSymbol).push(record);
    if (!byNews.has(record.news.id)) byNews.set(record.news.id, []);
    byNews.get(record.news.id).push(record);
  }

  const top_assets = [...byAsset].map(([symbol, items]) => {
    const confidenceCount = (level) => items.filter(({impact}) => impact.confidence === level).length;
    const latest = items.reduce((current, item) => item.newsOrder < current.newsOrder ? item : current);
    return {
      asset_symbol:symbol, asset_name:items[0].impact.symbol, asset_type:items[0].asset?.asset_type ?? "unknown",
      sector:SECTORS[symbol] ?? null, impact_count:items.length,
      high_confidence_count:confidenceCount("high"), medium_confidence_count:confidenceCount("medium"),
      low_confidence_count:confidenceCount("low"),
      relation_types:[...new Set(items.map(({impact}) => impact.relation))].sort(),
      latest_news_title:latest.news.title, latest_published_at:latest.news.time,
    };
  }).sort((a, b) => b.impact_count - a.impact_count || b.high_confidence_count - a.high_confidence_count || a.asset_symbol.localeCompare(b.asset_symbol)).slice(0, limit);

  const recent_contributors = [...byNews.values()].sort((a, b) => a[0].newsOrder - b[0].newsOrder).slice(0, limit).map((items) => ({
    news_id:items[0].news.id, title:items[0].news.title, source_name:items[0].news.source,
    published_at:items[0].news.time, asset_symbols:[...new Set(items.map(({impact}) => impact.assetSymbol))].sort(),
  }));

  return {
    generated_at:new Date().toISOString(), data_source_state:"offline_fallback_not_backend",
    total_news_count:byNews.size, total_impact_count:records.length, top_assets,
    asset_type_breakdown:breakdown(records, ({asset}) => asset?.asset_type, "asset_type"),
    sector_breakdown:breakdown(records, ({impact}) => SECTORS[impact.assetSymbol], "sector"),
    relation_type_breakdown:breakdown(records, ({impact}) => impact.relation, "relation_type"),
    confidence_breakdown:breakdown(records, ({impact}) => impact.confidence, "confidence"),
    recent_contributors,
  };
}
