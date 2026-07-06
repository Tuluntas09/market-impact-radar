import { useEffect, useMemo, useState } from "react";
import { getAlertRules, previewAlerts } from "../api/client.js";
import { ALERT_RULE_METADATA } from "../alerts/localAlertPreview.js";

export default function AlertPreviewPanel({ data, watchlist, onOpenAsset }) {
  const trackedSymbols = useMemo(() => [...watchlist].sort(), [watchlist]);
  const trackedKey = trackedSymbols.join(",");
  const [ruleMetadata, setRuleMetadata] = useState(ALERT_RULE_METADATA);
  const [metadataState, setMetadataState] = useState("loading");
  const [enabledRules, setEnabledRules] = useState(() => new Set(ALERT_RULE_METADATA.filter((rule) => rule.default_enabled).map((rule) => rule.id)));
  const [minConfidence, setMinConfidence] = useState("medium");
  const [limit, setLimit] = useState(20);
  const [preview, setPreview] = useState(null);
  const [previewState, setPreviewState] = useState("idle");
  const enabledKey = [...enabledRules].sort().join(",");
  const metadataIndex = useMemo(() => new Map(ruleMetadata.map((rule) => [rule.id, rule])), [ruleMetadata]);

  useEffect(() => {
    const controller = new AbortController();
    getAlertRules(controller.signal).then((rules) => {
      setRuleMetadata(rules);
      setMetadataState("api");
    }).catch((error) => {
      if (error.name !== "AbortError") {
        setRuleMetadata(ALERT_RULE_METADATA);
        setMetadataState("offline");
      }
    });
    return () => controller.abort();
  }, []);

  useEffect(() => {
    if (!trackedSymbols.length) {
      setPreview(null);
      setPreviewState("empty_watchlist");
      return undefined;
    }
    if (!enabledRules.size) {
      setPreview({candidate_count:0,candidates:[],data_source_state:"offline_fallback_not_backend"});
      setPreviewState("no_rules");
      return undefined;
    }
    const controller = new AbortController();
    setPreviewState("loading");
    previewAlerts({tracked_asset_symbols:trackedSymbols,enabled_rules:[...enabledRules],min_confidence:minConfidence,limit}, data, controller.signal)
      .then((result) => { setPreview(result); setPreviewState(result.data_source_state === "offline_fallback_not_backend" ? "offline" : "ready"); })
      .catch((error) => { if (error.name !== "AbortError") { setPreview(null); setPreviewState("error"); } });
    return () => controller.abort();
  }, [trackedKey, enabledKey, minConfidence, limit, data]);

  function toggleRule(ruleId) {
    setEnabledRules((current) => {
      const next = new Set(current);
      if (next.has(ruleId)) next.delete(ruleId); else next.add(ruleId);
      return next;
    });
  }

  const sourceLabel = preview?.data_source_state === "persisted" ? "Local API data" :
    preview?.data_source_state === "fixture_fallback" ? "Development fixture data" :
    preview?.data_source_state === "offline_fallback_not_backend" ? "Offline fixture fallback" : "Preview waiting";

  return <section className="alert-preview-panel" aria-labelledby="alert-preview-title">
    <div className="alert-heading"><div><span>Preview only · No notifications are sent</span><h2 id="alert-preview-title">Alert Preview</h2></div><b>{preview?.candidate_count ?? 0} candidates</b></div>
    <div className="alert-rule-summary"><span>{enabledRules.size} of {ruleMetadata.length} preview rules selected</span><div><button type="button" onClick={() => setEnabledRules(new Set(ruleMetadata.map((rule) => rule.id)))}>Enable all preview rules</button><button type="button" onClick={() => setEnabledRules(new Set())}>Clear preview rules</button></div></div>
    {metadataState === "loading" ? <p className="alert-state" role="status">Loading rule metadata from the local API…</p> : null}
    {metadataState === "offline" ? <p className="alert-state" role="status">Rule metadata unavailable from the local API. Using mirrored offline metadata.</p> : null}
    {!trackedSymbols.length ? <p className="alert-empty">Track assets to preview rule matches. Preview only; no notifications are sent.</p> : <>
      <div className="alert-assets"><span>Tracked assets used</span><div>{trackedSymbols.map((symbol) => <b key={symbol}>{symbol}</b>)}</div></div>
      <div className="alert-selectors"><label>Minimum confidence<select value={minConfidence} onChange={(event) => setMinConfidence(event.target.value)}><option value="high">High</option><option value="medium">Medium</option><option value="low">Low</option></select></label><label>Candidate limit<select value={limit} onChange={(event) => setLimit(Number(event.target.value))}><option value={5}>5</option><option value={10}>10</option><option value={20}>20</option></select></label></div>
      <fieldset className="alert-rules"><legend>Local rules</legend>{ruleMetadata.map((rule) => <label key={rule.id}><input type="checkbox" checked={enabledRules.has(rule.id)} onChange={() => toggleRule(rule.id)} /><span><strong>{rule.label}</strong><small>{rule.description}</small></span></label>)}</fieldset>
      <div className="alert-source"><span>Source/provenance</span><b>{sourceLabel}</b></div>
      {previewState === "loading" ? <p className="alert-state" role="status">Loading candidate preview…</p> : null}
      {previewState === "offline" ? <p className="alert-state" role="status">The local API is unavailable. Candidate results use the offline fixture fallback.</p> : null}
      {previewState === "error" ? <p className="alert-state" role="status">Candidate preview is temporarily unavailable.</p> : null}
      {previewState === "no_rules" ? <p className="alert-empty">Select at least one local rule to calculate preview-only candidates.</p> : null}
      <div className="alert-candidates">{preview?.candidates.map((candidate) => <article key={`${candidate.news_id}-${candidate.asset_symbol}`}><div className="alert-candidate-meta"><button type="button" className="candidate-asset-open" onClick={() => onOpenAsset?.(candidate.asset_symbol)}>{candidate.asset_name} · {candidate.confidence} confidence</button><b>{candidate.provenance_status}</b></div><h3>{candidate.title}</h3><small>{candidate.source_name} · {candidate.published_at}</small><p>{candidate.reason}</p><div className="matched-rules"><span>Matched rules</span>{candidate.matched_rules.map((ruleId) => <b key={ruleId}>{metadataIndex.get(ruleId)?.label ?? ruleId}</b>)}</div></article>)}</div>
      {previewState !== "loading" && enabledRules.size > 0 && preview && !preview.candidates.length ? <p className="alert-empty">No alert candidates match the selected local rules and filters.</p> : null}
    </>}
  </section>;
}
