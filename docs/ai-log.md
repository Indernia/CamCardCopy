# AI collaboration log

One entry per archived OpenSpec change: change name, what the AI generated, what I corrected, test results.

## add-app-skeleton (archived 2026-11-05)

- **Generated:** proposal.md, specs for app-shell + card-storage, design.md, tasks.md; then the app shell (custom tab bar, Home/Tools/Settings placeholders, scan placeholder), CardHolder empty state with inert ⊕ (`cardholder.add`, TODO(P01-S08)) and non-editable search pill, populated list and read-only card detail; SwiftData `BusinessCard`/`Note`/`CardGroup` models, `CardRecord`/`NoteRecord`/`GroupRecord`, `CardRepository` with SwiftData + in-memory implementations, ModelContainerFactory (`Application Support/CamCard.store`, reset incl. `.CamCard_SUPPORT`), LaunchConfiguration (`-uiTestEmptyStore`/`-uiTestSeedCards`, DEBUG-only), StoreBootstrap (always ensures "Ungrouped"), SeedData (VIP/Customer/Supplier/Partner/Industry Peer + 3 cards); tests T01, T18 UI (T12/T13 assertions + relaunch persistence), CardRepositoryTests (T18-U1..U5, T16, seed idempotence, reset).
- **Corrected:** test IDs (T18→T12 list / T13 detail; Home placeholder→ASSUMPTION); missing inert ⊕; unknown-id scenario moved to CRUD requirement; nil round-trip rule reworded to be testable; store path aligned to `CamCard.store` + `.CamCard_SUPPORT/_EXTERNAL_DATA` (verified with a Core Data probe — direct SwiftData probe failed on a macro-plugin error); real `CardGroup` model with many-to-many + `ensureGroup(named:)`; notes `.cascade` + T18-U4; T15/P00-S03 explicitly deferred. Also: test targets set `parallelizable = "NO"` in the shared scheme (my sandbox's DTServiceHub connection failed on clone simulators); UI tests were run by me in Terminal.app because the AI's sandbox could not run xcodebuild test; design.md still says the project is "not modified" — the xcscheme edit remains undocumented in design.md.
- **Test results:** full suite green — 14 passed, 0 failed on iPhone 17 (CardRepositoryTests ×10, template ×2, T01 ×1, T18 persistence ×1), from `Test-CamCard Copy-2026.11.05_17-23-36-+0800.xcresult`, `** TEST SUCCEEDED **`.

## add-card-capture (archived 2026-11-08)

- **Generated:** proposal.md, specs for card-capture (11 requirements) + app-shell (REMOVED scan placeholder / ADDED scan opens capture), design.md, tasks.md; then the capture flow — `ScanFlowView` (single fullScreenCover + NavigationStack), `CameraView` chrome (Close, Basic/High Accuracy pill, inert ••• and mode labels, card frame, "Tap to light up", Album, shutter; no "5" counter), camera permission state machine (`CameraAuthorization`, `CameraViewModel`, `.noCamera` skips the prompt), `CameraSession` (nonisolated, serial queue) + `CameraPreviewView`, PhotoKit album picker (`PhotoLibraryProviding`/`PhotoKitLibrary`/`FakePhotoLibrary`, `AlbumPickerView` with Recents → "<" album list → album grid, exact limited banner with verbatim "Camcard", denied state), detection behind `CardDetecting` with `VisionCardDetector` (@concurrent, downscaled input) + CI perspective correction, `ScanHandoff`, exact "Card area not found" alert with hidden chrome + greyed shutter, `EditCardView` shell (Retake / disabled Save / empty "Full Name"), DEBUG hooks (`-uiTestScanStubCard/NoCard/CameraDenied`, `-uiTestPhotoLibrary*`); Info.plist camera + photo usage strings; tests CardDetection/CameraPermission/PhotoLibrary/LaunchConfiguration/ScanHandoff unit suites and T02, T05Album, T05T06Capture, T03T20 UI suites; manual-check checklist.
- **Corrected:** album back-chevron navigation (Recents → album list → album grid) added in a second proposal round; album must always go through the picker in UI tests (scan stubs replace only the shutter); task order fixed so CameraView exists before the album UI test; "Camcard" kept verbatim in the banner and recorded as decided. During apply: `EditCardView` moved to Features/EditCard/ and `ScanHandoff.swift` added to design.md D8 (design/code drift). Flaky album → Edit Card navigation fixed by triggering the scan from the picker's `onDisappear` (3rd attempt, after 400 ms delay and immediate-push attempts raced the cover dismissal). Real-device bugs found in manual checks and fixed: Retake froze the preview (session now starts in `.onAppear` when authorized), shutter crashed with no camera (`canStartScan` requires `.authorized`; `capturePhoto()` returns nil without an active video connection), alert toggles froze the UI (stable layout — card frame outside the conditional; Edit Card thumbnail decoded off-main via ImageIO; "Recognizing"-style spinner during detection). I run xcodebuild myself since the AI sandbox corrupted macro plugins/hung; the AI read results from pasted output or logs.
- **Test results:** full suite green — 55 passed, 0 failed on iPhone 17 simulator (30 unit + 25 UI), post-fix run of 2026-11-08 (`** TEST SUCCEEDED **`); targeted reruns of CameraPermissionTests, T05T06CaptureUITests, T03T20CameraDeniedUITests and T02CameraUITests all green. Manual checks 5.1 (real iPhone) and 5.2 (PhotoKit states) all Pass per docs/manual-checks/add-card-capture.md.

## add-shell-placeholders (archived 2026-11-25)

- **Generated:** proposal.md, app-shell delta spec (REMOVED "Tab shell" and "Home placeholder"; ADDED "Tab navigation shell", "Home tab content", "CardHolder top bar", "Tools tab content", "Settings root content", "Settings General read-only screen", "Inert placeholder contract"), design.md, tasks.md; then `HomeView` (P00-S01), `ToolsView` with the Recommend / Smart sync selector (P30-S01/S02), `SettingsView` (P10-S01) with General as the only live row, `SettingsGeneralView` (P11-S01, read-only, toggles disabled), the inert CardHolder bell, identifiers and `TODO(P##-S##)` markers on every placeholder; removed `PlaceholderView`; `T21ShellPlaceholderUITests` (5 tests).
- **Corrected:** apply ran in Trae on 2026-11-08 and those corrections were not written down at the time. In this session: the shared scheme had `parallelizable = "NO"` on the unit target and the attribute missing (meaning NO) on the UI target, left over from a Trae workaround that didn't help. The UI target is now `parallelizable = "YES"`. The test command now ends with `-collect-test-diagnostics never`, because xcodebuild spent 10 minutes on a sysdiagnose after one failure. Full-suite runs temporarily use `-parallel-testing-worker-count 3` while the Mac is on Low Power Mode.
- **Test results:** full suite green on 2026-11-25 with the project's exact command: 93 passed, 0 failed (56 unit + 37 UI, including all 5 T21 tests), `** TEST SUCCEEDED **`, 737 s across 5 parallel clones.

## add-card-recognition (archived 2026-11-25)

- **Generated:** proposal.md, card-recognition spec (10 requirements) and a card-capture delta (Edit Card hand-off modified), design.md, tasks.md; then `TextRecognizing` / `RecognizedCard` / `CardFields`, `VisionTextRecognizer` (accurate, en-US, no language correction, `@concurrent`), `CardFieldParser` (labelled lines, email/URL regex, phone detection, position heuristics for name/title/company, extra phones/emails, fax excluded, no dataset literals), recognition inside `ScanHandoff` (nil on failure or empty text), `recognitionPhase` plus the "Recognizing…" progress state (P04-S02, ASSUMPTION), editable Edit Card rows in P05-S02 order, the `-uiTestRecognizeDatasetImage` DEBUG hook; tests `DatasetFixtures`, `CardRecognitionTests` (end-to-end accuracy against ground-truth.json), `CardParsingTests`, extended `ScanHandoffTests` / `LaunchConfigurationTests`, `T07RecognitionUITests`.
- **Corrected:** apply ran in Trae on 2026-11-08 and those corrections were not written down at the time. In this session: nothing in recognition itself. Task 5.2 (real-device check) was **deferred by the user** and archived as incomplete; it is still open and goes in `docs/manual-checks/add-card-recognition.md` when it's run.
- **Test results:** full suite on 2026-11-25 with the project's exact command: 93 passed, 0 failed, `** TEST SUCCEEDED **` (CardRecognitionTests, CardParsingTests, ScanHandoffTests and all 4 T07 UI tests green).

## add-card-saving (archived 2026-11-25)

- **Generated:** proposal.md, card-saving spec (8 requirements), card-capture delta (hand-off shell replaced by enabled Save, save hand-off, capture source), card-storage delta (extra phones/emails), design.md, tasks.md; then `extraPhones` / `extraEmails` on `BusinessCard` / `CardRecord` / the SwiftData mapping, `CardSaver` + `EditedCardValues` (trimmed blanks become nil, never fabricate, "Ungrouped", exactly one auto Note "Card Saved yyyy-MM-dd HH:mm / From: Taking photo|Importing photo"), `ScanSource` on the hand-off, Save wiring with an `isSaving` guard and error alert, `CardImageThumbnail` extracted from Edit Card, `CardSavedView` (P06-S01, Group/Note/Sync/Export inert with TODO markers, no AI assistant panel), `ScanRoute.cardSaved`, Done → CardHolder and "Take the next" → camera; tests `CardSavingTests` (both harnesses), extended `CardRepositoryTests` / `ScanHandoffTests`, `T12SaveCardUITests` (3 tests).
- **Corrected:** D8 (Option A, persist extra phones/emails) and D9 (allow saving with all fields empty) were still marked "DECISION REQUIRED" although the code already used them; the user confirmed both. The first full run caught a second test still asserting the old disabled Save (`T05T06CaptureUITests.testT05AlbumCardFixtureReachesEditCard`); with the user's approval it now expects Save enabled, and task 6.1 / design.md list it.
- **Test results:** first full run 92/93 (only that stale assertion failed); after the fix, full suite 93 passed, 0 failed, `** TEST SUCCEEDED **` on 2026-11-25 (all 3 T12 tests green, including survives-relaunch with no launch arguments).

## add-visual-foundation (archived 2026-11-25)

- **Generated:** proposal.md, a new visual-style spec (7 requirements), an app-shell delta (tab bar look modified, shared route list added), design.md (D1–D9 with values measured from the reference screenshots and a file-ownership table for the parallel milestone 2 changes), tasks.md. Sonnet implemented it in a worktree: `CCColor` / `CCFont` tokens, `CCComponents` (tinted header layout, plain `CCIconButton`, `ccPushedNavigationBar` with `.sharedBackgroundVisibility(.hidden)`, `CCPlaceholderPage`), `AppRoute` + `SettingsPage` + `.appRoutes()` with stub destinations in the Messages, Settings and DigitalCard folders, restyled `MainTabBar` with filled selected icons and the `.isSelected` trait, light-only appearance, and the `config.yaml` fix. Tests: `ThemeTests` (3), `AppRouteTests` (3), `T22VisualFoundationUITests` (3). Haiku did the visual and flow check on the agent's simulator.
- **Corrected:** the user approved the plan unchanged. The 5.2 visual check found the tab bar about 11 pt too high; Opus measured that the P00-S01 scan button is 43 pt, not the 56 pt in design D6. The button is now 44 pt, the icons 18 pt and the row bottom-aligned, which puts everything within 1 pt of the reference (D6, the spec and the proposal updated). The first worktree was branched from the out-of-date GitHub `origin/main`; the agent stopped correctly, the branch was reset to local `main`, and with the user's OK `main` was pushed so later worktrees start from current code. The temporary `-parallel-testing-worker-count 3` rule was removed once the Mac was back on power.
- **Test results:** full suite on `main` with the project's exact command: 102 passed, 0 failed (62 unit + 40 UI), `** TEST SUCCEEDED **` in 489 s. Targeted after the fix: T22, T02, T21 and T01 13/13.

## fix-pushed-page-chrome (archived 2026-11-25)

- **Generated:** proposal.md, a visual-style delta ("Plain toolbar icons" and "Pushed-page navigation bar" modified, tab bar hidden on pushed pages), design.md, tasks.md. Opus implemented it directly on `main` as the prerequisite for the three parallel milestone 2 changes: `CCColor.navInk` (#232323) and `navDivider` (#F1F1F1), a `tint` parameter on `CCIconButton`, `TabBarVisibility` (an observable counter of pushed pages, injected by `RootView`, which hides `MainTabBar` while it is above 0), and `ccPushedNavigationBar` reporting appear/disappear and drawing the divider. Tests: `ThemeTests` extended, new `TabBarVisibilityTests` (4).
- **Corrected:** while cross-checking the three screen drafts, Opus found that every captured pushed page has no tab bar and a #232323 chevron, and that two drafts proposed duplicate fixes to the shared files, so this prerequisite replaced them. At approval the user settled the shared form-field rule: fields accept typing and save nothing (the Login email box in add-settings-pages was changed to match). The first full run stopped with a UI test runner start-up timeout ("Timed out waiting for AX loaded notification") while agent simulators were being created; no assertion failed, and the unchanged rerun was green.
- **Test results:** targeted ThemeTests + TabBarVisibilityTests 7/7. Simulator check passed (chevron #232323, divider #F1F1F1, no tab bar, tab bar back after `nav.back`; `docs/manual-checks/fix-pushed-page-chrome.md`). Full suite with the project's exact command: 106 passed, 0 failed (66 unit + 40 UI), `** TEST SUCCEEDED **` in 785 s.

## add-tools-messages-digital-card (archived 2026-11-26)

- **Generated:** proposal.md, a `messages` spec, a `digital-card-creation` spec and an app-shell delta ("Tools tab content" modified), plus design.md and tasks.md. Sonnet implemented it in a worktree:
  - Tools restyled: 176×188 tiles, radius 12, red "New" badge on AI Transcription, a selector with the `.isSelected` trait.
  - Messages (P31-S01) → Biz Tips (P32-S01) as inert copies.
  - Create your card steps 1–3 (P33-S01/S02/S03), with neutral template bars and fields that accept typing and save nothing.
  - A DEBUG-only `-uiTestOpenRoute` hook that pushes a route onto the Tools stack.
  - Tests: `UITestRouteHookTests` (2) and `T23ToolsMessagesDigitalCardUITests` (3).
- **Corrected:**
  - At approval the user chose: neutral template bars, fixed "Sunday", and fields that accept typing but save nothing (shared with Settings' Login box).
  - The first Haiku check was blocked: the simulator tool had no access to the agent's simulator until the user granted it, and `simctl launch` hung under load.
  - Its measurements used the wrong reference offset. Opus recalibrated on the status-bar clock: `y_pt = y_px/1.537 + 3.1` for top-anchored elements, neighbour distances for bottom-anchored ones, and the bar divider on pushed pages.
  - The user decided to keep the iOS 27 navigation bar on pushed pages, which is about 15 pt taller than CamCard's.
  - Fix round 1 (Sonnet) brought every offset within about 1 pt and swapped hand-typed colours for tokens.
  - Fix round 2 (Opus) moved the selector up 3.7 pt.
  - Deferred to the milestone audit: pushed-page title ink #151314 against the reference's #1E1E1E.
- **Test results:** targeted runs in the worktree green (UITestRouteHookTests 2/2, T23 3/3, T21 5/5, T22 3/3). Full suite on `main` after the merge with the project's exact command: 111 passed, 0 failed (68 unit + 43 UI), `** TEST SUCCEEDED **` in 445 s.

## add-settings-pages (archived 2026-11-26)

- **Generated:** proposal.md, design.md and tasks.md; a `settings-pages` spec with 12 requirements; and an app-shell delta that removes "Settings root content", adds "Settings root and row navigation" and modifies General. Sonnet implemented it in a worktree:
  - Settings root restyled (P10-S01a/b) and General (P11).
  - Inert visual copies of Language, Notifications, Privacy, System permissions, Help and Feedback, Invite friends, About, the personal-information checklist, Login via email and Upgrade Plans (P12–P21).
  - Every row wired; Account and Sync stays a "Not built yet" page and Resume In-APP Purchases stays inert.
  - Toggles show their captured state and don't move.
  - The Login email box accepts typing and saves nothing.
  - About shows our own version, with no IntSig copyright line.
  - Tests: new `T25SettingsPagesUITests` (6). With approval, the T21 Settings test was renamed `testSettingsRowsExistAndOpenTheirPages`, and the Language block was removed from T22.
- **Corrected:**
  - At approval the user chose: fields accept typing and save nothing, toggles show the observed state, About shows our own version with no IntSig line.
  - The simulator tool needed the user to grant access to the agent's simulator.
  - Haiku's first check measured against the wrong reference offset. The corrected rule: clock-calibrated for top-anchored elements; neighbour distances for bottom-anchored elements, because the reference phone is about 22 pt shorter and cropped; the bar divider on pushed pages.
  - Fix round 1 (Sonnet), each item re-measured before changing it:
    - P21 Premium tab look and a single title.
    - P10 card heights.
    - P19 table offset and margins.
    - P20 heading, and a ScrollView for the keyboard.
    - P14 row height, P16 row pitch, P15 card height, P17 icon gap.
    - Shared colours swapped in for hand-typed ones.
  - In Haiku's re-check the only remaining mismatch (P17 icons) was a mis-measurement. Opus measured 23 pt against the reference's 24.7.
  - Deferred to the milestone audit: text on Invite friends is slightly larger than the reference.
- **Test results:** targeted in the worktree: T25 6/6, T21 5/5, T22 3/3. Full suite on `main` after the merge: the first run had 0 assertion failures but one UI runner timed out on start-up; the unchanged rerun passed 117, failed 0 (68 unit + 49 UI), `** TEST SUCCEEDED **` in 553 s.

## polish-home-cardholder (archived 2026-11-26)

- **Generated:** proposal.md, a `cardholder-search` spec and an app-shell delta (three requirements removed and re-added, three modified), plus design.md and tasks.md. Sonnet implemented it in a worktree:
  - Home (P00-S01) and CardHolder (P01-S01) restyled.
  - Both bells open Messages, the crown opens Upgrade Plans, and Create New Card opens Create your card step 1.
  - A barebones ⊕ menu with inert items (`TODO(P01-S08)`).
  - CardHolder search by name and company (P01-S04/05/06, ASSUMPTION); it is inert while CardHolder is empty.
  - Thumbnail and detail now prefer the processed (cropped) image (milestone 1 bug 4).
  - Tests: `CardHolderSearchTests` (8), `T15SearchUITests` (5), `T24HomeCardHolderUITests` (3). With approval, the T21 Home loop now expects bell, crown and create to push a page; T21's CardHolder bell test is renamed `testCardHolderBellOpensMessages`; three blocks were removed from T22.
- **Corrected:**
  - At approval the user chose: barebones ⊕ menu, search inert when empty, Home search inert until milestone 4.
  - Haiku's first check measured against the wrong reference offset and assumed the wrong phone height. The corrected rule: clock-calibrated for top-anchored elements; neighbour distances for bottom-anchored and flexible ones; the tab bar frozen.
  - Fix round 1 (Sonnet), each item re-measured first: Home header and tiles moved up about 10 pt; the oversized bell and stats glyphs shrunk; the empty-state spacing on both screens; CardHolder header and bell size; design.md D1 corrected; Cancel also dismisses the keyboard.
  - Haiku's re-check: every measured item within ±3 pt and all hand-run flows passing. The cropped-image path is covered only by the unit test, because the seed cards have no image.
  - At merge, Opus resolved the expected T22 conflict by deleting the then-empty `testT22InertControlsStayInert`, as planned.
  - The first full run lost two UI runners to start-up timeouts (load average 786 while five simulator clones booted). With the user's approval, the project test command now caps workers with `-parallel-testing-worker-count 3`.
  - Deferred to the milestone audit: CardHolder header icons positioned with `.offset`.
- **Test results:** targeted in the worktree, every suite green on the final code in separate runs. Full suite on `main` after the merge with the project's exact command (now with 3 workers): 132 passed, 0 failed (76 unit + 56 UI), `** TEST SUCCEEDED **` in 1216 s.

## Reference update from screen recording (2026-11-26)

- **Generated:** a project skill, `camcard-video-states`, that splits a screen recording into its stable screens with ffmpeg, flags revisits, makes contact sheets and suggests the closest reference screenshot. It checks the real CamCard app against `reference/` (reference mode) or a clone against it (review mode). Opus ran it on `ScreenRecording_11-26-2026 11-19-32_1.MP4` (fresh install, logged out, CamCard 8.66.0, 3:47) and labelled all 94 screens in `reference/video-captures/ScreenRecording_11-26-2026_11-19-32_1/states.md`.
- **Corrected:**
  - 13 missing states captured: P00-S02, P01-S02, P01-S03, P02-S03, P02-S05, P03-S03, P04-S02 (three phases, a/b/c), P05-S02, P05-S05, P05-S06, P06-S02.
  - 11 new states: P00-S04/05/06 (splash, onboarding, tracking prompt), P01-S12 (sync sign-in reminder), P02-S07 (High Accuracy sign-in sheet), P03-S07 (iOS limited picker), P06-S03 (recognition feedback sheet), P21-S02/03 (first-launch paywall, limited offer), P30-S04/05 (AI Templates popup, AI Transcription).
  - State diagram rebuilt as Launch, Navigation shell, CardHolder and Scan flow. "Capture, card detected → Edit Card" and "Card Saved Done → CardHolder" confirmed; first launch now starts at the splash, not Home.
  - Findings: Basic OCR errors are shown uncorrected ("Ofkafor"); the camera counter is the High Accuracy quota; the camera keeps the last mode; permissions are asked on first use; Home never lists scanned cards; the group picker after Save is off by default.
  - Inferred, not verified: X on the camera landing on CardHolder for a scan started from Home; whether the camera auto-captures.
- **Test results:** no app code changed. Cross-check: every screenshot named in observations.md exists and every file in `reference/screenshots/` is referenced; every diagram state has an observations row; all four diagrams parse and render in Mermaid 11. Raw frames (56 MB) are kept out of git.
