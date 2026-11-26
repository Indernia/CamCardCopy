# Proposal: fix-milestone-2-audit

## Why

The milestone 2 audit (`docs/manual-checks/milestone-2-audit.md`, 2026-11-26) compared the merged app on "iPhone 17" with the reference screenshots. It found six visible differences that the per-change checks missed, because each one sits in a shared component or across screens:

| # | Difference | Evidence |
|---|---|---|
| A1 | Pushed pages with a grey page (General, Language, Notifications, Privacy, Permissions, Help, P19, Messages, Biz Tips) are grey behind the navigation bar. Every captured pushed bar is white; Upgrade Plans' is cream `#FFFCF3` | Reference bar pixels on P11–P20, P31–P33 |
| A2 | The selected tab label is semibold in the reference and regular in ours | P00, P01, P10, P30 |
| A3 | Home promo tiles: subtitles ("AI Summary", "99.99% Accuracy") render about 30% too wide; titles about 7% | P00-S01 |
| A4 | Home "Search Card Holder" placeholder about 6% too wide | P00-S01 |
| A5 | CardHolder title about 11% too narrow | P01-S01 |
| A6 | Settings toggles use the larger iOS 27 switch with a darker off track. The captured switch is about 51×31 pt, track `#E9E9EB`, white knob | P11-S01 |

A7 (the reference typeface renders about 5–8% wider at the same height across the app) is **accepted** as a font difference and not changed here (user, 2026-11-26).

## What Changes

- The shared pushed-page bar gets an opaque bar background: white by default, cream `#FFFCF3` on Upgrade Plans.
- The selected tab label uses semibold.
- Home promo titles, subtitles and the search placeholder, and the CardHolder title, change size to match P00-S01 and P01-S01.
- Settings toggles get a custom switch look matching P11-S01. They stay inert, and they still report their value to accessibility, so the existing toggle assertions hold.

No behavior, route, identifier or test assertion changes.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `visual-style`: "Pushed-page navigation bar" (opaque bar background).
- `app-shell`: "Tab navigation shell" (semibold selected label), "Home tab content and entries" (type sizes), "CardHolder top bar with Messages entry" (title size).
- `settings-pages`: "Settings pages are inert visual copies" (switch look).

## Impact

- Code: `Support/Theme/CCComponents.swift`, `Features/Shell/MainTabBar.swift`, `Features/Shell/HomeView.swift`, `Features/CardHolder/CardHolderView.swift`, `Features/Settings/SettingsPageComponents.swift`, `Features/Settings/UpgradePlansView.swift`.
- Tests: none change. The full suite must stay green.
- Implemented by Opus directly on `main` (shared files, small), with a simulator check and one full-suite run.
