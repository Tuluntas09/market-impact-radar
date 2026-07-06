import AssetTag from "./AssetTag.jsx";
import ConfidenceBadge from "./ConfidenceBadge.jsx";

export default function NewsCard({item,watchlist,onOpenAsset}) {
  const primary=item.impacts[0];
  const isMatch=item.impacts.some((impact) => watchlist.has(impact.assetSymbol));
  return <article className={`news-card${isMatch ? " news-card--match" : ""}`}>
    <div className="news-meta"><span>{item.source}</span><time>{item.time}</time></div>
    <div className="provenance-line"><span>Provenance tracked</span><b>{item.provenanceStatus ?? "local fixture"}</b></div>
    {isMatch ? <span className="match-label">Watchlist match</span> : null}<span className="category">{item.category}</span>
    <h2>{item.title}</h2><p className="summary">{item.summary}</p>
    <div className="section-label">Potentially affected assets</div>
    <div className="asset-list">{item.impacts.map((impact) => <AssetTag key={impact.assetSymbol} {...impact} selected={watchlist.has(impact.assetSymbol)} onOpen={onOpenAsset}/>)}</div>
    <div className="explanation"><div><span>Possible market relevance</span><ConfidenceBadge level={primary.confidence}/></div><p>{primary.explanation}</p></div>
    <footer>Descriptive context only · This is not investment advice</footer>
  </article>;
}