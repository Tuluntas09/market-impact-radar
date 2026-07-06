import { useEffect, useState } from "react";
import { loadImpactMap } from "../api/client.js";

const ASSET_TYPES = ["", "currency", "commodity", "equity", "crypto", "index", "sector_index"];
const RELATION_TYPES = ["", "direct", "indirect", "sector", "macro", "currency", "commodity", "crypto"];
const CONFIDENCE_LEVELS = ["", "high", "medium", "low"];

function titleCase(value) {
  return value.replaceAll("_", " ").replace(/\b\w/g, (letter) => letter.toUpperCase());
}

function Breakdown({ title, items, labelKey }) {
  const maximum = Math.max(1, ...items.map((item) => item.impact_count));
  return <section className="analytics-card"><h2>{title}</h2>
    {items.length ? <div className="bar-list">{items.map((item) => <div className="bar-row" key={item[labelKey]}>
      <div><span>{titleCase(item[labelKey])}</span><b>{item.impact_count}</b></div>
      <i><em style={{width:`${(item.impact_count / maximum) * 100}%`}} /></i>
    </div>)}</div> : <p className="analytics-empty">No mappings match these filters in the available development dataset.</p>}
  </section>;
}

export default function ImpactMapView({ data, watchlist, onOpenAsset, filters, onFiltersChange }) {
  const {assetType,relationType,confidence}=filters;
  const [analytics, setAnalytics] = useState(null);

  useEffect(() => {
    const controller = new AbortController();
    loadImpactMap({asset_type:assetType,relation_type:relationType,confidence}, data, controller.signal)
      .then(setAnalytics).catch((error) => { if (error.name !== "AbortError") setAnalytics(null); });
    return () => controller.abort();
  }, [assetType, relationType, confidence, data]);

  const sourceLabel = analytics?.data_source_state === "persisted" ? "Local API data" :
    analytics?.data_source_state === "fixture_fallback" ? "Development fixture data" :
    analytics?.data_source_state === "offline_fallback_not_backend" ? "Offline fixture data" : "Loading local analytics";

  return <section className="impact-map-view" aria-labelledby="impact-map-title">
    <div className="page-intro"><div><p>Descriptive coverage</p><h1 id="impact-map-title">Impact Map</h1></div><span className="count-badge">{sourceLabel}</span></div>
    <p className="lede">Summarize dataset coverage by related asset, relation type, and mapping confidence. Counts are descriptive, not rankings.</p>
    <div className="analytics-filters">
      <label>Asset type<select value={assetType} onChange={(event) => onFiltersChange((current) => ({...current,assetType:event.target.value}))}>{ASSET_TYPES.map((value) => <option key={value || "all"} value={value}>{value ? titleCase(value) : "All asset types"}</option>)}</select></label>
      <label>Relation type<select value={relationType} onChange={(event) => onFiltersChange((current) => ({...current,relationType:event.target.value}))}>{RELATION_TYPES.map((value) => <option key={value || "all"} value={value}>{value ? titleCase(value) : "All relations"}</option>)}</select></label>
      <label>Confidence<select value={confidence} onChange={(event) => onFiltersChange((current) => ({...current,confidence:event.target.value}))}>{CONFIDENCE_LEVELS.map((value) => <option key={value || "all"} value={value}>{value ? titleCase(value) : "All confidence"}</option>)}</select></label>
    </div>
    <div className="analytics-totals"><div><span>Related news</span><strong>{analytics?.total_news_count ?? "—"}</strong></div><div><span>Impact mappings</span><strong>{analytics?.total_impact_count ?? "—"}</strong></div></div>
    <section className="analytics-card top-assets"><h2>Top related assets</h2>
      {analytics?.top_assets.length ? analytics.top_assets.map((asset, index) => <article key={asset.asset_symbol}><button type="button" className="top-asset-open" onClick={() => onOpenAsset(asset.asset_symbol)}>
        <span className="asset-rank">{String(index + 1).padStart(2, "0")}</span><div><div className="asset-title"><strong>{asset.asset_name}</strong>{watchlist.has(asset.asset_symbol) ? <b>Tracked</b> : null}</div>
        <small>{asset.asset_symbol} · {titleCase(asset.asset_type)} · {asset.relation_types.join(", ")}</small>
        <p>{asset.latest_news_title}</p></div><em>{asset.impact_count}</em></button>
      </article>) : <p className="analytics-empty">No related assets match these filters.</p>}
    </section>
    <div className="analytics-grid">
      <Breakdown title="Asset type coverage" items={analytics?.asset_type_breakdown ?? []} labelKey="asset_type" />
      <Breakdown title="Relation types" items={analytics?.relation_type_breakdown ?? []} labelKey="relation_type" />
      <Breakdown title="Confidence" items={analytics?.confidence_breakdown ?? []} labelKey="confidence" />
      <Breakdown title="Sector coverage" items={analytics?.sector_breakdown ?? []} labelKey="sector" />
    </div>
    <section className="analytics-card contributors"><h2>Recent contributing news</h2>
      {analytics?.recent_contributors.map((item) => <article key={item.news_id}><div><strong>{item.title}</strong><small>{item.source_name} · {item.published_at}</small></div><div>{item.asset_symbols.map((symbol) => <span key={symbol}>{symbol}</span>)}</div></article>)}
    </section>
    <footer className="analytics-disclaimer">Counts describe coverage in the available development dataset. This is not investment advice.</footer>
  </section>;
}
