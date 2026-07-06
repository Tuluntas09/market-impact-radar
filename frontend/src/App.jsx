import { useEffect,useMemo,useState } from "react";
import { loadRadarData,runFixtureIngestion } from "./api/client.js";
import AssetDetailView from "./components/AssetDetailView.jsx";
import ImpactMapView from "./components/ImpactMapView.jsx";
import NewsCard from "./components/NewsCard.jsx";
import SettingsView from "./components/SettingsView.jsx";
import WatchlistView from "./components/WatchlistView.jsx";
import { fixtureAssets,normalizedFixtureNews } from "./data/fixtureNews.js";

const WATCHLIST_KEY="market-impact-radar:watchlist:v1";
const navItems=["Radar","Watchlist","Impact Map","Settings"];
const navIcons=["◉","☆","⌁","⚙"];
function readWatchlist(){try{const stored=JSON.parse(localStorage.getItem(WATCHLIST_KEY));return Array.isArray(stored)?new Set(stored.filter((item)=>typeof item==="string")):new Set();}catch{return new Set();}}

export default function App(){
  const [activeTab,setActiveTab]=useState("Radar");
  const [radarFilter,setRadarFilter]=useState("all");
  const [data,setData]=useState({news:normalizedFixtureNews,assets:fixtureAssets,source:"loading"});
  const [watchlist,setWatchlist]=useState(readWatchlist);
  const [selectedAssetSymbol,setSelectedAssetSymbol]=useState(null);
  const [previousTab,setPreviousTab]=useState("Radar");
  const [impactFilters,setImpactFilters]=useState({assetType:"",relationType:"",confidence:""});
  useEffect(()=>{const controller=new AbortController();loadRadarData(controller.signal).then(setData).catch(()=>{});return()=>controller.abort();},[]);
  useEffect(()=>{localStorage.setItem(WATCHLIST_KEY,JSON.stringify([...watchlist]));},[watchlist]);
  const visibleNews=useMemo(()=>radarFilter==="all"?data.news:data.news.filter((item)=>item.impacts.some((impact)=>watchlist.has(impact.assetSymbol))),[data.news,radarFilter,watchlist]);
  function toggleAsset(symbol){setWatchlist((current)=>{const next=new Set(current);if(next.has(symbol))next.delete(symbol);else next.add(symbol);return next;});}
  function openAsset(symbol){setPreviousTab(activeTab);setSelectedAssetSymbol(symbol);}
  function navigate(item){setSelectedAssetSymbol(null);setActiveTab(item);}
  async function handleFixtureIngestion(){const result=await runFixtureIngestion();setData(await loadRadarData());return result;}
  let content;
  if(selectedAssetSymbol) content=<AssetDetailView symbol={selectedAssetSymbol} data={data} watchlist={watchlist} onToggle={toggleAsset} onBack={()=>{setSelectedAssetSymbol(null);setActiveTab(previousTab);}}/>;
  else if(activeTab==="Watchlist") content=<WatchlistView assets={data.assets} watchlist={watchlist} onToggle={toggleAsset} onOpenAsset={openAsset}/>;
  else if(activeTab==="Impact Map") content=<ImpactMapView data={data} watchlist={watchlist} onOpenAsset={openAsset} filters={impactFilters} onFiltersChange={setImpactFilters}/>;
  else if(activeTab==="Settings") content=<SettingsView onRunFixture={handleFixtureIngestion} data={data} watchlist={watchlist} onOpenAsset={openAsset}/>;
  else content=<section aria-labelledby="radar-title"><div className="page-intro"><div><p>Fixture-backed market context</p><h1 id="radar-title">Radar</h1></div><span className={`source-status source-status--${data.source}`}><i/>{data.source==="api"?"Using local API":data.source==="loading"?"Checking local API":"Using offline fixture data"}</span></div><p className="lede">Explore how development news maps to affected assets, with source context and transparent explanations.</p><div className="filter-tabs" aria-label="Radar filter"><button type="button" className={radarFilter==="all"?"active":""} aria-pressed={radarFilter==="all"} onClick={()=>setRadarFilter("all")}>All news</button><button type="button" className={radarFilter==="watchlist"?"active":""} aria-pressed={radarFilter==="watchlist"} onClick={()=>setRadarFilter("watchlist")}>Relevant news <span>{watchlist.size}</span></button></div>{visibleNews.length?<div className="feed">{visibleNews.map((item)=><NewsCard key={item.id} item={item} watchlist={watchlist} onOpenAsset={openAsset}/>)}</div>:<div className="empty-state"><strong>No watchlist-related news</strong><p>Track assets in the Watchlist tab or return to all news.</p></div>}</section>;
  return <div className="app-shell"><header className="topbar"><div className="brand-mark" aria-hidden="true">⌁</div><div><strong>Market Impact Radar</strong><span>News → affected assets, with transparent explanations</span></div></header><main>{content}</main><nav className="bottom-nav" aria-label="Primary navigation">{navItems.map((item,index)=><button key={item} className={!selectedAssetSymbol&&activeTab===item?"active":""} type="button" aria-current={!selectedAssetSymbol&&activeTab===item?"page":undefined} aria-label={`Open ${item}`} onClick={()=>navigate(item)}><span aria-hidden="true">{navIcons[index]}</span>{item}</button>)}</nav></div>;
}