import { useEffect, useMemo, useRef, useState } from "react";
import { loadAssetDetail } from "../api/client.js";
import ConfidenceBadge from "./ConfidenceBadge.jsx";

const CONFIDENCE = ["low","medium","high"];
const LIMITS = [5,10,20];
const titleCase = (value) => value.replaceAll("_"," ").replace(/\b\w/g,(letter) => letter.toUpperCase());

function Breakdown({title,items,labelKey}) {
  return <section className="detail-card"><h2>{title}</h2>{items.length ? <div className="detail-breakdown">{items.map((item) => <div key={item[labelKey]}><span>{titleCase(item[labelKey])}</span><b>{item.impact_count}</b></div>)}</div> : <p>No mappings match these filters.</p>}</section>;
}

export default function AssetDetailView({symbol,data,watchlist,onToggle,onBack}) {
  const [minConfidence,setMinConfidence] = useState("low");
  const [relationType,setRelationType] = useState("");
  const [limit,setLimit] = useState(10);
  const [detail,setDetail] = useState(null);
  const [state,setState] = useState("loading");
  const titleRef=useRef(null);
  useEffect(() => {if(detail) titleRef.current?.focus();},[symbol,detail?.asset.symbol]);
  const relationOptions = useMemo(() => [...new Set(data.news.flatMap((news) => news.impacts.filter((impact) => impact.assetSymbol === symbol).map((impact) => impact.relation)))].sort(),[data.news,symbol]);

  useEffect(() => {
    const controller = new AbortController();
    setState("loading");
    loadAssetDetail(symbol,{min_confidence:minConfidence,relation_type:relationType,limit,include_alert_preview:true},data,controller.signal)
      .then((result) => {setDetail(result);setState(result?.data_source_state === "offline_fallback_not_backend" ? "offline" : "ready");})
      .catch((error) => {if(error.name !== "AbortError") setState("error");});
    return () => controller.abort();
  },[symbol,minConfidence,relationType,limit,data]);

  const tracked = watchlist.has(symbol);
  const sourceLabel = detail?.data_source_state === "persisted" ? "Local persisted data" : detail?.data_source_state === "fixture_fallback" ? "Local API fixture data" : "Offline fixture fallback";
  return <section className="asset-detail-view" aria-labelledby="asset-detail-title">
    <button type="button" className="detail-back" onClick={onBack}>← Back</button>
    {state === "loading" ? <p className="detail-state" role="status">Loading asset detail…</p> : null}
    {state === "error" || !detail ? <div className="empty-state"><strong>Asset detail is unavailable</strong><p>Return to the previous view and try again.</p></div> : <>
      <header className="detail-hero"><div><p>Asset Detail</p><h1 id="asset-detail-title" ref={titleRef} tabIndex={-1}>{detail.asset.name}</h1><span>{detail.asset.symbol} · {titleCase(detail.asset.asset_type)}</span></div><div><b className={tracked ? "tracked-badge" : "untracked-badge"}>{tracked ? "Tracked" : "Not tracked"}</b><button type="button" onClick={() => onToggle(symbol)}>{tracked ? "Remove tracked asset" : "Track asset"}</button></div></header>
      <div className="detail-meta"><span>Source/provenance</span><b>{sourceLabel}</b>{detail.asset.country ? <span>Country: {detail.asset.country}</span> : null}{detail.asset.sector ? <span>Sector: {detail.asset.sector}</span> : null}</div>
      {state === "offline" ? <p className="detail-state" role="status">The local API is unavailable. This view uses deterministic offline fixture data.</p> : null}
      <div className="detail-controls"><label>Minimum confidence<select value={minConfidence} onChange={(event) => setMinConfidence(event.target.value)}>{CONFIDENCE.map((value) => <option key={value} value={value}>{titleCase(value)}</option>)}</select></label><label>Relation type<select value={relationType} onChange={(event) => setRelationType(event.target.value)}><option value="">All relation types</option>{relationOptions.map((value) => <option key={value} value={value}>{titleCase(value)}</option>)}</select></label><label>News limit<select value={limit} onChange={(event) => setLimit(Number(event.target.value))}>{LIMITS.map((value) => <option key={value} value={value}>{value}</option>)}</select></label></div>
      <div className="detail-totals"><div><span>Related news</span><strong>{detail.summary.related_news_count}</strong></div><div><span>Impact mappings</span><strong>{detail.summary.impact_count}</strong></div></div>
      <div className="detail-grid"><Breakdown title="Confidence breakdown" items={detail.confidence_breakdown} labelKey="confidence"/><Breakdown title="Relation types" items={detail.relation_type_breakdown} labelKey="relation_type"/></div>
      <section className="detail-card"><h2>Related news</h2><div className="detail-news">{detail.related_news.map((item) => <article key={`${item.news_id}-${item.relation_type}`}><div><span>{item.source_name} · {item.published_at}</span><b>{item.provenance_status}</b></div><h3>{item.title}</h3><p>{item.summary}</p><div className="detail-news-tags"><span>{titleCase(item.relation_type)}</span><ConfidenceBadge level={item.confidence}/></div><small>{item.explanation}</small></article>)}</div>{!detail.related_news.length ? <p>No related news matches these filters.</p> : null}</section>
      <section className="detail-card detail-alert"><div><h2>Alert candidate preview</h2><span>Preview only · No notifications are sent</span></div><strong>{detail.alert_preview?.candidate_count ?? 0}</strong><p>Matched rules describe why current mappings qualify for this local preview.</p></section>
      <footer className="detail-disclaimer">Descriptive mapping of available development data. Not investment advice.</footer>
    </>}
  </section>;
}