import { readFile } from "node:fs/promises";
const read=(path)=>readFile(new URL(path,import.meta.url),"utf8");
const [app,tag,detail,watchlist,impact,alert,styles]=await Promise.all([read("../src/App.jsx"),read("../src/components/AssetTag.jsx"),read("../src/components/AssetDetailView.jsx"),read("../src/components/WatchlistView.jsx"),read("../src/components/ImpactMapView.jsx"),read("../src/components/AlertPreviewPanel.jsx"),read("../src/styles.css")]);
const checks=[
  [app.includes('<nav className="bottom-nav"')&&app.includes("aria-current"),"Bottom navigation must expose current-page semantics."],
  [app.includes("aria-pressed={radarFilter"),"Radar filters must expose pressed state."],
  [tag.includes('<button type="button"')&&tag.includes("aria-label"),"Asset tags must be named native buttons."],
  [detail.includes('<button type="button" className="detail-back"')&&detail.includes('tabIndex={-1}'),"Detail back and focus target must remain keyboard-ready."],
  [detail.includes("<label>Minimum confidence<select")&&detail.includes("<label>Relation type<select"),"Detail filters must retain native labels."],
  [watchlist.includes('<button type="button"')&&impact.includes('className="top-asset-open"')&&alert.includes('className="candidate-asset-open"'),"All detail entry points must remain buttons."],
  [!/[<]div[^>]*onClick=/.test(app+tag+detail+watchlist+impact+alert),"Clickable div patterns are not allowed."],
  [styles.includes(":focus-visible")&&styles.includes("@media(max-width:420px)")&&styles.includes("overflow-wrap:anywhere"),"Focus and narrow-screen safeguards must remain present."],
];
const failures=checks.filter(([passed])=>!passed).map(([,message])=>message);
if(failures.length){console.error(failures.join("\n"));process.exit(1);}
console.log("Interactive semantics and responsive safeguards check passed.");