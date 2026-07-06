# Accessibility Notes

## v0.6B improvements

Interactive asset tags, Watchlist rows, Impact Map rows, Alert Preview asset labels, Back, filters, and bottom navigation use native controls. Bottom navigation exposes its current page, Radar filters expose pressed state, and selected states retain text or shape cues in addition to color.

A high-contrast `:focus-visible` treatment covers buttons, selectors, checkboxes, and programmatic Asset Detail entry focus. Asset Detail moves focus to its heading after loading so keyboard users receive context. Loading and offline messages use status semantics without interruptive alerts.

Impact Map filters are lifted to the app-level state so opening and returning from Asset Detail does not reset them. The browser-local watchlist remains versioned in localStorage and is not affected by navigation or offline fallback.

## Responsive behavior

At narrow widths, grid controls collapse, long titles and asset names wrap, chips remain multi-line, analytics columns become single-column, and status/header groups wrap. The app includes safe bottom padding for the fixed navigation and device inset. Reduced-motion preferences minimize animation.

## Validation boundary

`npm run test:accessibility` is intentionally lightweight. It checks durable source contracts but does not replace assistive-technology or browser testing. Use [QA Browser Checklist](QA_BROWSER_CHECKLIST.md) for keyboard order, focus visibility, compact layout, state persistence, and fallback verification.

No new data provider, notification delivery, external API, scraping implementation, secret, or scheduler is part of this work. The app remains descriptive and non-advisory.
## Presentation copy

The v0.7A checklist uses semantic section, heading, ordered-list, and paragraph elements. It adds no custom interaction. Updated framing preserves concise labels, wrapping behavior, focus treatment, and non-color source/state cues established in v0.6B.