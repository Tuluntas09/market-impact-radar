export default function AssetTag({symbol,assetSymbol,relation,selected=false,onOpen}) {
  return <button type="button" className={`asset-tag${selected ? " asset-tag--selected" : ""}`} onClick={() => onOpen?.(assetSymbol)} aria-label={`Open Asset Detail for ${symbol}`}><strong>{symbol}</strong><small>{relation}</small></button>;
}