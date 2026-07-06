import { useEffect, useState } from "react";
import { getIngestionStatus, getProviderReadiness } from "../api/client.js";
import AlertPreviewPanel from "./AlertPreviewPanel.jsx";

function formatRunTime(value) {
  return value ? new Intl.DateTimeFormat(undefined, {dateStyle:"medium",timeStyle:"short"}).format(new Date(value)) : "Not run yet";
}

function RequirementFlag({ active, children }) {
  return <span className={active ? "requirement-flag active" : "requirement-flag"}>{children}: {active ? "Yes" : "No"}</span>;
}

export default function SettingsView({ onRunFixture, data, watchlist, onOpenAsset }) {
  const [status, setStatus] = useState({status:"loading",provider_name:null});
  const [readiness, setReadiness] = useState({state:"loading",providers:[],summary:null});
  const [isRunning, setIsRunning] = useState(false);
  const [message, setMessage] = useState("");

  useEffect(() => {
    const controller = new AbortController();
    Promise.allSettled([getIngestionStatus(controller.signal), getProviderReadiness(controller.signal)]).then(([statusResult, readinessResult]) => {
      if (statusResult.status === "fulfilled") setStatus(statusResult.value);
      else if (statusResult.reason.name !== "AbortError") setStatus({status:"unavailable",provider_name:null});
      if (readinessResult.status === "fulfilled") setReadiness({state:"available",...readinessResult.value});
      else if (readinessResult.reason.name !== "AbortError") setReadiness({state:"unavailable",providers:[],summary:null});
    });
    return () => controller.abort();
  }, []);

  async function runFixture() {
    setIsRunning(true);
    setMessage("");
    try {
      const result = await onRunFixture();
      setStatus(result);
      setMessage("Fixture ingestion finished. Provenance is available on ingested news.");
    } catch {
      setMessage("The local API is unavailable. Offline fixture data remains active.");
    } finally {
      setIsRunning(false);
    }
  }

  return <section className="settings-view" aria-labelledby="settings-title">
    <div className="page-intro"><div><p>Development controls</p><h1 id="settings-title">Settings</h1></div><span className="count-badge">v0.7A local</span></div>
    <p className="lede">Prepare and explain the local demo. Fixture ingestion, alert preview, and provider governance remain clearly separated.</p>
    <section className="demo-checklist" aria-labelledby="demo-checklist-title"><div><span>Presentation helper</span><h2 id="demo-checklist-title">Demo checklist</h2></div><ol><li>Run fixture ingestion.</li><li>Track USDTRY, GARAN, and BTC.</li><li>Show Radar matches and Asset Detail.</li><li>Compare Impact Map coverage and Alert Preview.</li></ol><p>Local development data only · No external provider access</p></section>
    <div className="ingestion-panel">
      <div className="ingestion-heading"><div><span>Data/source status · Fixture ingestion</span><h2>Local source foundation</h2></div><b>{status.status?.replace("_", " ")}</b></div>
      <dl>
        <div><dt>Provider name</dt><dd>{status.provider_name ?? "None"}</dd></div>
        <div><dt>Last run time</dt><dd>{formatRunTime(status.finished_at)}</dd></div>
        <div><dt>Inserted count</dt><dd>{status.inserted_count ?? 0}</dd></div>
        <div><dt>Duplicate count</dt><dd>{status.duplicate_count ?? 0}</dd></div>
      </dl>
      <button type="button" onClick={runFixture} disabled={isRunning}>{isRunning ? "Running fixture ingestion…" : "Run fixture ingestion"}</button>
      {message ? <p role="status">{message}</p> : null}
    </div>

    <AlertPreviewPanel data={data} watchlist={watchlist} onOpenAsset={onOpenAsset} />

    <section className="provider-readiness" aria-labelledby="provider-readiness-title">
      <div className="provider-heading"><div><span>Fixture-only execution · Governance gate</span><h2 id="provider-readiness-title">Provider readiness</h2></div>
        {readiness.summary ? <b>{readiness.summary.executable_providers.length} executable</b> : null}</div>
      {readiness.state === "unavailable" ? <p className="provider-offline">Provider readiness unavailable while using offline fixture data.</p> : null}
      {readiness.state === "loading" ? <p className="provider-offline">Checking local provider configuration…</p> : null}
      <div className="provider-list">{readiness.providers.map((provider) => <article key={provider.provider_name}>
        <div className="provider-title"><div><strong>{provider.display_name}</strong><small>{provider.source_type.replaceAll("_", " ")}</small></div>
          <span className={provider.execution_allowed ? "provider-status enabled" : "provider-status"}>{provider.execution_allowed ? "Execution enabled" : "Execution disabled"}</span></div>
        <div className="provider-flags">
          <RequirementFlag active={provider.requires_license_review}>Terms review required</RequirementFlag>
          <RequirementFlag active={provider.requires_api_key}>Credentials required</RequirementFlag>
          <RequirementFlag active={provider.attribution_required}>Attribution required</RequirementFlag>
          <RequirementFlag active={provider.redistribution_restricted === true}>Redistribution restricted</RequirementFlag>
        </div>
        <p>{provider.notes}</p>
      </article>)}</div>
      {readiness.summary ? <div className="next-step"><strong>Authorized integration pending</strong><p>{readiness.summary.next_step}</p></div> : null}
    </section>
    <div className="policy-note"><strong>Local development data</strong><p>Only the fixture provider can execute. External adapter stubs contain no network integration or credentials.</p></div>
  </section>;
}
