import { ALERT_RULES, buildLocalAlertPreview } from "../alerts/localAlertPreview.js";

const PRIORITY = {low:1,medium:2,high:3};
const SECTORS = {XU100:"Broad market",XBANK:"Banking",GARAN:"Banking",AKBNK:"Banking",THYAO:"Transportation",AAPL:"Technology",TSLA:"Automotive"};
const COUNTRIES = {XU100:"TR",XBANK:"TR",USDTRY:"TR",EURTRY:"TR",THYAO:"TR",GARAN:"TR",AKBNK:"TR",AAPL:"US",TSLA:"US"};
const ALIASES = {USDTRY:["USD/TRY","dollar lira"],EURTRY:["EUR/TRY","euro lira"],THYAO:["Turkish Airlines"]};

function breakdown(records, value, key, order) {
  const counts = new Map();
  for (const record of records) counts.set(value(record), (counts.get(value(record)) ?? 0) + 1);
  const entries = [...counts];
  entries.sort(order ? (a,b) => order.indexOf(a[0]) - order.indexOf(b[0]) : (a,b) => b[1] - a[1] || a[0].localeCompare(b[0]));
  return entries.map(([label,impact_count]) => ({[key]:label,impact_count}));
}

export function buildLocalAssetDetail(data, symbol, filters = {}) {
  const asset = data.assets.find((item) => item.symbol === symbol);
  if (!asset) return null;
  const minimum = PRIORITY[filters.min_confidence ?? "low"];
  const records = [];
  data.news.forEach((news,newsOrder) => news.impacts.forEach((impact) => {
    if (impact.assetSymbol === symbol && PRIORITY[impact.confidence] >= minimum && (!filters.relation_type || impact.relation === filters.relation_type)) records.push({news,newsOrder,impact});
  }));
  records.sort((a,b) => PRIORITY[b.impact.confidence] - PRIORITY[a.impact.confidence] || a.newsOrder - b.newsOrder || a.news.title.localeCompare(b.news.title));
  const limit = Number(filters.limit ?? 20);
  const related_news = records.slice(0,limit).map(({news,impact}) => ({news_id:news.id,title:news.title,summary:news.summary,source_name:news.source,published_at:news.time,provenance_status:news.provenanceStatus ?? "fixture",relation_type:impact.relation,confidence:impact.confidence,explanation:impact.explanation}));
  const count = (level) => records.filter(({impact}) => impact.confidence === level).length;
  let alert_preview = null;
  if (filters.include_alert_preview) {
    const filteredNews = data.news.map((news) => ({...news,impacts:news.impacts.filter((impact) => records.some((record) => record.news.id === news.id && record.impact.assetSymbol === impact.assetSymbol && record.impact.relation === impact.relation))}));
    alert_preview = buildLocalAlertPreview({...data,news:filteredNews},{tracked_asset_symbols:[symbol],enabled_rules:ALERT_RULES,min_confidence:filters.min_confidence ?? "low",limit});
  }
  return {generated_at:new Date().toISOString(),data_source_state:"offline_fallback_not_backend",asset:{...asset,country:COUNTRIES[symbol] ?? null,sector:SECTORS[symbol] ?? null,aliases:ALIASES[symbol] ?? [asset.name]},summary:{related_news_count:new Set(records.map(({news}) => news.id)).size,impact_count:records.length,high_confidence_count:count("high"),medium_confidence_count:count("medium"),low_confidence_count:count("low"),relation_types:[...new Set(records.map(({impact}) => impact.relation))].sort(),latest_published_at:records[0]?.news.time ?? null},confidence_breakdown:breakdown(records,({impact}) => impact.confidence,"confidence",["high","medium","low"]),relation_type_breakdown:breakdown(records,({impact}) => impact.relation,"relation_type"),related_news,alert_preview};
}