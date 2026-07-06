# Impact Engine Specification

Normalized tags select deterministic rules. Each rule emits an asset, relation type, confidence, and curated explanation; duplicate symbols are removed in first-match order. Unknown tags produce no mapping.

High confidence indicates an explicit subject or well-defined linkage, medium a meaningful sector or cost exposure, and low a broader contextual association. Confidence does not describe price direction or magnitude.

During ingestion, stored category and tags are converted to the existing domain model, mapped synchronously, and persisted in the same transaction. A later classifier must preserve this schema, provenance, explainability, compliance checks, and deterministic fallback.

## Analytics use

Impact Map reads completed mappings; it does not rerun or alter classification rules. Confidence counts describe mapping confidence, while coverage counts describe frequency in the available dataset. Neither expresses asset attractiveness.

## Alert preview use

Alert rules consume completed impact mappings; they do not classify news or change confidence. The direct-match rule accepts medium-or-higher confidence. Sorting uses confidence priority, publication time, symbol, and title. Candidate frequency is descriptive and not a ranking.

## Asset Detail reuse

Asset Detail consumes the impact engine's existing mappings; it does not classify news again. Confidence counts describe mapping confidence, relation types preserve the engine's explanatory category, and explanations are returned unchanged. Deterministic ordering uses confidence priority, publication time, then title.