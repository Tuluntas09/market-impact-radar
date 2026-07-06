# Demo Script

## Preparation

1. Start the backend and frontend using the README commands.
2. Open the app at the frontend address.
3. Keep the browser near 390px wide for the mobile presentation.

## Presentation flow

1. **Radar:** introduce the fixture-backed source indicator and explain that each news card includes affected assets, confidence, relation type, and provenance.
2. **Fixture ingestion:** open Settings and run fixture ingestion. Point out inserted and duplicate counts.
3. **Watchlist:** track USDTRY, GARAN, and BTC. Explain that tracked state stays only in browser localStorage.
4. **Radar matches:** return to Radar, select Relevant news, and show the visible watchlist-match treatment.
5. **Asset Detail:** open an asset tag from a news card. Show filters, confidence and relation breakdowns, related news, source state, and the Back interaction.
6. **Impact Map:** show aggregate mapping coverage and explain that counts describe the dataset rather than investment attractiveness.
7. **Alert Preview:** return to Settings and show candidates for tracked assets. State that this is preview only and no notifications are sent.
8. **Provider Readiness:** show the deterministic fixture provider and the three disabled adapter stubs. Explain that external integration is intentionally blocked pending authorization and terms review.
9. **Offline fallback:** stop the backend and refresh. Show the offline fixture indicator, preserved watchlist, Radar, and Asset Detail.
10. **Close:** Market Impact Radar is descriptive and non-advisory, uses no external provider, and requires no secrets.

## Suggested timing

- Product framing: 20 seconds
- Radar and Watchlist: 35 seconds
- Asset Detail and Impact Map: 40 seconds
- Alert Preview and Provider Readiness: 35 seconds
- Offline fallback and close: 20 seconds