export default function PlaceholderView({ title, description }) {
  return <section className="placeholder" aria-labelledby="placeholder-title"><span aria-hidden="true">⌁</span><p>Planned workspace</p><h1 id="placeholder-title">{title}</h1><div>{description}</div><small>This area is intentionally inactive in v0.2.</small></section>;
}
