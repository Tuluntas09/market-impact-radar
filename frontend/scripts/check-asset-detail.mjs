import { buildLocalAssetDetail } from "../src/assetDetail/localAssetDetail.js";
import { fixtureAssets, normalizedFixtureNews } from "../src/data/fixtureNews.js";
const data={assets:fixtureAssets,news:normalizedFixtureNews};
const detail=buildLocalAssetDetail(data,"USDTRY",{min_confidence:"low",relation_type:"",limit:20,include_alert_preview:true});
if(!detail||detail.summary.impact_count!==3||detail.related_news.length!==3||detail.alert_preview.candidate_count!==3) throw new Error("Offline Asset Detail fixture contract failed.");
const high=buildLocalAssetDetail(data,"USDTRY",{min_confidence:"high",relation_type:"macro",limit:1,include_alert_preview:false});
if(high.summary.impact_count!==1||high.related_news.length!==1||high.alert_preview!==null) throw new Error("Offline Asset Detail filters failed.");
if(buildLocalAssetDetail(data,"UNKNOWN",{})!==null) throw new Error("Unknown assets must not be fabricated.");
console.log("Offline Asset Detail contract check passed.");