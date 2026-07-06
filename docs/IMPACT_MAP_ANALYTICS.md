# Impact Map Analytics

Impact Map is descriptive analytics over the newsâ€“asset mappings available in the current dataset. It summarizes coverage by asset, asset type, sector metadata, relation type, and confidence, and links counts back to contributing news.

It is a descriptive mapping view and does not rank investment attractiveness. A larger count means only that more mappings exist in the selected fixture or locally persisted development data.

## Data states

- `fixture_fallback`: the local API has no persisted news and uses deterministic fixtures.
- `persisted`: analytics use SQLite news and mappings.
- `offline_fallback_not_backend`: the frontend computed a lightweight equivalent because the local API was unavailable.

No external provider is connected. Filters narrow the mapping set before totals, breakdowns, top assets, and contributors are calculated. Top assets sort by mapping count, then high-confidence count, then symbol.

## Asset Detail relationship

Impact Map asset rows open Asset Detail for the selected symbol. Both views use the same current news and impact mappings, source-state labels, sector metadata, and descriptive confidence semantics. Impact Map summarizes dataset coverage; Asset Detail exposes the underlying filtered mappings and related news without creating separate analytics storage.