import { ALERT_RULE_METADATA, ALERT_RULES, OFFLINE_EVALUATOR_RULE_IDS, buildLocalAlertPreview } from "../src/alerts/localAlertPreview.js";
import { fixtureAssets, normalizedFixtureNews } from "../src/data/fixtureNews.js";

const EXPECTED_BACKEND_RULE_IDS = ["high_confidence_watchlist_match","medium_confidence_direct_match","macro_currency_watchlist_match","commodity_watchlist_match","crypto_watchlist_match","company_disclosure_watchlist_match"];
const EXPECTED_CANDIDATES = [
  ["n1","USDTRY",["high_confidence_watchlist_match"]],
  ["n2","USDTRY",["high_confidence_watchlist_match","macro_currency_watchlist_match"]],
  ["n3","GARAN",["high_confidence_watchlist_match","medium_confidence_direct_match","company_disclosure_watchlist_match"]],
  ["n6","USDTRY",["high_confidence_watchlist_match"]],
  ["n8","BTC",["high_confidence_watchlist_match","crypto_watchlist_match"]],
];
const prohibited = [/\bbuy\b/i,/\bsell\b/i,/\bhold\b/i,/\btarget price\b/i,/\bexpected return\b/i,/\bguaranteed\b/i,/\brecommendation\b/i,/\bopportunity\b/i,/\bsignal\b/i,/\btrade\b/i,/\baction required\b/i];
function equal(left,right){return JSON.stringify(left)===JSON.stringify(right);}
const failures=[];
const metadataIds=ALERT_RULE_METADATA.map((rule)=>rule.id);
if(!equal(metadataIds,EXPECTED_BACKEND_RULE_IDS))failures.push("Local metadata IDs differ from the expected backend contract.");
if(!equal(ALERT_RULES,EXPECTED_BACKEND_RULE_IDS))failures.push("Local default rule IDs differ from the backend contract.");
if(!equal(OFFLINE_EVALUATOR_RULE_IDS,EXPECTED_BACKEND_RULE_IDS))failures.push("Offline evaluator support differs from the backend contract.");
if(!ALERT_RULE_METADATA.every((rule)=>rule.default_enabled===true&&rule.preview_only===true))failures.push("Rule defaults or preview-only flags differ.");
for(const rule of ALERT_RULE_METADATA)for(const pattern of prohibited)if(pattern.test(`${rule.label} ${rule.description}`))failures.push(`${rule.id} contains prohibited copy: ${pattern}`);
const preview=buildLocalAlertPreview({news:normalizedFixtureNews,assets:fixtureAssets},{tracked_asset_symbols:["USDTRY","GARAN","BTC"],enabled_rules:ALERT_RULES,min_confidence:"medium",limit:20});
const snapshot=preview.candidates.map((candidate)=>[candidate.news_id,candidate.asset_symbol,candidate.matched_rules]);
if(!equal(snapshot,EXPECTED_CANDIDATES))failures.push("Offline candidate results differ from the backend fixture contract.");
const keys=preview.candidates.map((candidate)=>`${candidate.news_id}:${candidate.asset_symbol}`);
if(new Set(keys).size!==keys.length)failures.push("Offline evaluator returned duplicate candidate keys.");
if(failures.length){console.error(failures.join("\n"));process.exit(1);}
console.log("Alert rule and fixture-result parity check passed.");
