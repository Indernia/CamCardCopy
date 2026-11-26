# Tasks

Implemented by Opus directly on `main`. Every xcodebuild test run adds `-collect-test-diagnostics never`, and full-suite runs also add `-parallel-testing-worker-count 3`.

## 1. Shared chrome

- [ ] 1.1 Add the `background` parameter and opaque toolbar background to `ccPushedNavigationBar`; pass cream from `UpgradePlansView` (D1). Verification: P11 and P31 bar pixels are `#FFFFFF`, P21 is `#FFFCF3`, and P16 scrolled shows no grey behind the bar.
- [ ] 1.2 Use the semibold selected tab label in `MainTabBar` (D2). Verification: the selected label renders bolder than the unselected ones on P00-S01; T22 selected-trait tests unchanged.

## 2. Type sizes and switch

- [ ] 2.1 Apply the D3 sizes in `HomeView` and `CardHolderView`. Verification: the D3 height and width rule against P00-S01 and P01-S01.
- [ ] 2.2 Add the D4 switch style to `SettingsToggleRow`. Verification: P11 toggles are about 51×31 pt with track `#E9E9EB`; tapping one doesn't change it.

## 3. Verify

- [ ] 3.1 Append the D5 results to `docs/manual-checks/milestone-2-audit.md`, with screenshots.
- [ ] 3.2 Run the full suite: `xcodebuild test -project "CamCard Copy.xcodeproj" -scheme "CamCard Copy" -destination "platform=iOS Simulator,name=iPhone 17" -collect-test-diagnostics never -parallel-testing-worker-count 3`. Verification: `** TEST SUCCEEDED **`, 0 failures.

## Workflow follow-up

- Archive, add the ai-log entry, commit and push `main`.
