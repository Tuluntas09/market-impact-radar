# QA Browser Checklist

Use this checklist with the local backend and frontend. Repeat the offline items after stopping the backend.

## Compact viewport

- Set the viewport to approximately 360px wide.
- Confirm cards, long titles, asset names, chips, filters, CSS bars, Settings sections, and Asset Detail stay within the viewport.
- Confirm chips and status labels wrap without hiding text.
- Confirm the fixed bottom navigation does not cover the final page content.

## Keyboard and semantics

- Start at the address bar and use Tab through the interface.
- Confirm every action receives a clearly visible focus outline.
- Confirm Radar filters expose selected state beyond color.
- Confirm bottom navigation identifies the current view.
- Confirm rule checkboxes have readable labels and all selectors have visible labels.
- Confirm Enter or Space activates native buttons, including asset tags and Back.

## Primary interaction paths

- From a Radar card, open Asset Detail using an affected-asset tag.
- From Watchlist, open Asset Detail using an asset row and a tracked chip.
- From Impact Map, choose a filter, open a top asset, return with Back, and confirm the filter remains selected.
- With tracked assets present, open Asset Detail from an Alert Preview candidate label.
- Confirm Back returns to the preceding primary view.
- Change Asset Detail confidence, relation, and limit controls; confirm totals and related news update.

## State and fallback

- Add an asset to the local watchlist, refresh, and confirm it remains tracked.
- Open and close Asset Detail; confirm the local watchlist remains unchanged.
- Stop the backend, refresh, and confirm offline fixture status appears while Radar, Impact Map, Alert Preview, and Asset Detail remain usable.
- Restart the backend before ingestion checks.

## Settings and provider boundaries

- Run fixture ingestion once and confirm a successful status and inserted count.
- Run it again and confirm duplicate count is shown without duplicate news rows.
- Confirm disabled provider cards remain visibly disabled.
- Confirm a disabled provider cannot be executed through the API.

## Compliance boundary

- Confirm Alert Preview says it is preview only and that no notifications are sent.
- Confirm the interface remains descriptive and includes the non-advisory footer where applicable.
## Presentation capture check

- Confirm the header promise is concise and fully visible.
- Confirm fixture/source indicators remain visible in each captured state.
- Confirm Impact Map counts are explicitly described as dataset coverage.
- Confirm Alert Preview states that no notifications are sent.
- Confirm Provider Readiness shows fixture-only execution and disabled adapters.
- Confirm screenshot files follow `SCREENSHOT_GUIDE.md`.
## Automated smoke relationship

The v0.7B smoke automates the stable core demo path. Continue using this checklist for visual quality, complete keyboard order, assistive-technology behavior, responsive edge cases, fixture-ingestion presentation, and exploratory offline checks. Automation supplements rather than replaces manual review.