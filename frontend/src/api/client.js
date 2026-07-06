import { buildLocalImpactMap } from "../analytics/localImpactMap.js";
import { buildLocalAlertPreview } from "../alerts/localAlertPreview.js";
import { fixtureAssets, normalizedFixtureNews } from "../data/fixtureNews.js";
import { buildLocalAssetDetail } from "../assetDetail/localAssetDetail.js";

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? "http://127.0.0.1:8000";

function formatTime(publishedAt) {
  return new Intl.DateTimeFormat(undefined, {month:"short",day:"numeric",hour:"2-digit",minute:"2-digit"}).format(new Date(publishedAt));
}

function normalizeApiData(news, assets, impacts) {
  const impactsByNews = new Map();
  for (const impact of impacts) {
    const current = impactsByNews.get(impact.news_id) ?? [];
    current.push({symbol:impact.asset_name,assetSymbol:impact.asset_symbol,relation:impact.relation_type,confidence:impact.confidence,explanation:impact.explanation});
    impactsByNews.set(impact.news_id, current);
  }
  return {news:news.map((item) => ({id:item.id,source:item.source,time:formatTime(item.published_at),title:item.title,summary:item.summary,category:item.category,impacts:impactsByNews.get(item.id) ?? [],provenanceStatus:item.provenance_status,sourceType:item.source_type})),assets,source:"api"};
}

async function getJson(path, signal) {
  const response = await fetch(`${API_BASE}${path}`, {signal});
  if (!response.ok) throw new Error(`Local API returned ${response.status}`);
  return response.json();
}

export async function loadRadarData(signal) {
  try {
    const [news, assets, impacts] = await Promise.all([getJson("/news", signal),getJson("/assets", signal),getJson("/impacts", signal)]);
    return normalizeApiData(news, assets, impacts);
  } catch (error) {
    if (error.name === "AbortError") throw error;
    return {news:normalizedFixtureNews,assets:fixtureAssets,source:"fixtures"};
  }
}

export async function getIngestionStatus(signal) {
  return getJson("/ingestion/status", signal);
}

export async function runFixtureIngestion() {
  const response = await fetch(`${API_BASE}/ingestion/run`, {
    method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify({provider:"fixture"}),
  });
  if (!response.ok) throw new Error(`Fixture ingestion returned ${response.status}`);
  return response.json();
}

export async function loadImpactMap(filters, localData, signal) {
  const params = new URLSearchParams();
  for (const [key, value] of Object.entries(filters)) if (value) params.set(key, value);
  try {
    return await getJson(`/analytics/impact-map?${params}`, signal);
  } catch (error) {
    if (error.name === "AbortError") throw error;
    return buildLocalImpactMap(localData, filters);
  }
}
export async function getProviderReadiness(signal) {
  const [providers, summary] = await Promise.all([
    getJson("/providers", signal), getJson("/providers/readiness", signal),
  ]);
  return {providers, summary};
}
export async function previewAlerts(request, localData, signal) {
  try {
    const response = await fetch(`${API_BASE}/alerts/preview`, {
      method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(request), signal,
    });
    if (!response.ok) throw new Error(`Alert preview returned ${response.status}`);
    return response.json();
  } catch (error) {
    if (error.name === "AbortError") throw error;
    return buildLocalAlertPreview(localData, request);
  }
}
export async function getAlertRules(signal) {
  return getJson("/alerts/rules", signal);
}
export async function loadAssetDetail(symbol, filters, localData, signal) {
  const params = new URLSearchParams();
  for (const [key,value] of Object.entries(filters)) if (value !== "" && value !== undefined && value !== null) params.set(key,String(value));
  try {
    return await getJson(`/assets/${encodeURIComponent(symbol)}/detail?${params}`,signal);
  } catch (error) {
    if (error.name === "AbortError") throw error;
    return buildLocalAssetDetail(localData,symbol,filters);
  }
}