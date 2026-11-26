# Design: fix-milestone-2-audit

## Context

The findings, evidence and measuring rules are in `docs/manual-checks/milestone-2-audit.md`. All six fixes are visual. They touch shared files, so Opus implements them on `main` with no worktree.

## Goals / Non-Goals

**Goals:** A1–A6 as listed in the proposal, each verified against its reference in the simulator.

**Non-Goals:**
- A7 (the typeface width).
- Any behavior, route, identifier or test change.
- The scan flow (milestone 3).

## Decisions

### D1: Pushed bar background (A1)

`ccPushedNavigationBar(title:)` gains `background: Color = CCColor.sheet` and applies `.toolbarBackground(background, for: .navigationBar)` and `.toolbarBackgroundVisibility(.visible, for: .navigationBar)`. The grey page background stays below the bar. `UpgradePlansView` passes `Color(hex: "#FFFCF3")`.

*Alternative:* give each page its own white strip. Rejected: nine call sites, and the bar is shared.

### D2: Selected tab label (A2)

`MainTabBar` uses `CCFont.tabLabel` at `.semibold` weight when selected and `.regular` otherwise. The size (10 pt) and colours are unchanged.

### D3: Type sizes (A3–A5)

Starting values:

| Element | Current | Target |
|---|---|---|
| Promo title | 15 medium | 14 medium |
| Promo subtitle | 13 (`CCFont.secondary`) | 10 |
| Search placeholder | 15 (`CCFont.row`) | 14 |
| CardHolder title | 18 (`CCFont.navTitle`) | 20 |

Because of A7, widths can't match exactly. Each size is final when the rendered string's height matches the reference within 0.5 pt and its width is within 8%. These are local font choices in `HomeView` and `CardHolderView`; the shared `CCFont` scale does not change.

### D4: Switch look (A6)

`SettingsToggleRow` applies a private `ToggleStyle`:
- 51×31 pt capsule, track `#E9E9EB` when off (accent `#50A6F8` when on, unused by current pages).
- 27 pt white knob with a soft shadow, on the left when off.

The style keeps the `Toggle` (`.constant` binding), so accessibility still reports a switch and its value, and the T21/T25 "value unchanged" assertions still apply. It isn't `.disabled`, so it isn't dimmed.

### D5: Verification

- Opus builds `main` on "iPhone 17" and screenshots P00-S01, P01-S01, P11-S01, P21-S01 and P31-S01.
- Checks:
  - bar pixel colour: white, and cream on P21;
  - selected tab label weight;
  - string heights and widths per D3;
  - toggle size and colours.
- Results are appended to `docs/manual-checks/milestone-2-audit.md`.
- Then one full-suite run with the project's exact command.

## Risks / Trade-offs

- **Risk:** iOS 27 may draw a scroll-edge blur over an opaque toolbar background. **Mitigation:** check it in the simulator on a scrolled page (P16).
- **Risk:** the custom switch is not the system control, so it loses the system haptic and animation. **Mitigation:** none needed; the toggles are inert anyway.

## Migration Plan

UI only. Rollback means reverting the commit.

## Open Questions

None.
