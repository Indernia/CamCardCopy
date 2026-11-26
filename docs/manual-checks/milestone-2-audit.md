# Milestone 2 audit

Date: 2026-11-26. By Opus on "iPhone 17" (iOS 27), `main` at `0cb634a`. Screenshots are in `milestone-2-audit/`.

Measuring rules:
- Reference mockup pixels to our points: `x_pt = (x_px − 8)/1.537`.
- Top-anchored elements: `y_pt = y_px/1.537 + 3.1`.
- Bottom-anchored and flexible elements: compare distances to neighbouring elements.
- Text size: compare the rendered width and height of the same string.

## Flows

The full suite (132/132 on `0cb634a`) covers every navigation-shell edge in `reference/state-diagram.md`: the tabs, bell → Messages → Biz Tips, Create New Card → steps 1–3, Smart sync, and Settings → P11–P20 and P21. The per-change Haiku checks walked them by hand.

In this audit I walked the tab roots and Settings → General by hand: all pass. The scan flow was not walked by hand. Its UI suites (T02–T12, T18) are green, and milestone 3 rebuilds it.

## Findings

| # | Where | Finding | Evidence | Proposed |
|---|---|---|---|---|
| A1 | Every pushed page with a grey page (General, Language, Notifications, Privacy, Permissions, Help, P19, Messages, Biz Tips) | The bar area is grey; in the reference it is white, with the grey starting under the bar | Reference bar `#FFFFFF` on all of P11–P20 and P31–P33; P21 is `#FFFCF3`. Ours `#F0F0F0` on P11 | `ccPushedNavigationBar` draws a white bar background (`CCColor.sheet`), with a parameter so P21 can pass cream |
| A2 | Tab bar | The selected tab label is semibold in the reference; ours is regular | P00 "Home", P01 "CardHolder", P30 "Tools", P10 "Settings" | `MainTabBar` uses the semibold weight when selected |
| A3 | Home promo tiles | Subtitle about 30% too large ("AI Summary" 71 pt wide vs 54.7); title about 7% too large (102 vs 95.6) | P00-S01 | Subtitle about 10 pt, title about 15 pt |
| A4 | Home search placeholder | About 6% too large (132.7 pt wide vs 124.9) | P00-S01 | Placeholder font one step down |
| A5 | CardHolder title | About 11% too small (92 pt wide vs 103) | P01-S01 | Title about 20 pt |
| A6 | Toggles (P11, P13, P14) | The iOS 27 switch is larger, and its off track darker than the reference's (about 51×31, light track) | P11-S01 | A custom `ToggleStyle` matching the captured switch (visual only; still inert) |
| A7 | Whole app | At the same text height, the reference type renders about 5–8% wider (row "Account and Sync" 128.8 vs 122.3 pt; "Sign in…" 230 vs 213). The reference app likely uses a different typeface or wider letter spacing | P10-S01a | Accept as a font difference (no bundled fonts), or add about +0.3 tracking globally. Recommend accepting |

## Deferred items from the milestone 2 changes

- **Pushed-page title ink.** Ours `#151314`; the references range from `#121212` to `#1E1E1E` (P12 `#121212`, P11 `#151515`, P16 `#161616`, P31 `#1E1E1E`). Within the spread: **no change.**
- **Invite friends text slightly larger.** This is A7, the font-width difference, not a size error: **covered by A7.**
- **CardHolder header uses `.offset`.** It works and is hit-testable. It exists because the existing tests look up the system bar by name (`navigationBars["CardHolder"]`), so replacing that bar with a custom header would change passing tests. **Keep it.** Revisit if the iOS bar layout changes.

## Not checked

- Dark-mode appearance (the app forces light mode).
- Dynamic Type.
- The scan flow by hand: milestone 3.
