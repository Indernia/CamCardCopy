# Tasks

Implemented in a worktree from `origin/main` (push local `main` first; design risk 4). Every xcodebuild test run adds `-collect-test-diagnostics never`; full-suite runs also add `-parallel-testing-worker-count 3`.

## 1. Reference

- [x] 1.1 Add P09-S01 (Card Details), P01-S13 (row swipe actions) and P09-S05 (delete reminder) to `reference/` from recording 11-55-24 (D1): screenshots, `observations.md` captured rows with exact text, missing rows removed, state-diagram edges. Verification: the screenshot files exist, every ID in the diagram has an observations row, and the Mermaid blocks parse.

## 2. Builders

- [ ] 2.1 Add `CardContactRows`, `ContactActionURL` and `CardNoteRow` (D3). Verification: new `CardDetailBuildersTests` cover card-03's three phones and two emails with their labels (T10), empty fields skipped, `tel:+13125550187`, `mailto:`, `https://` added, the Maps URL, and "Note: 11/26/2026 From: Importing photo" for an auto note.
- [ ] 2.2 Add `CardVCard` (D3). Verification: `CardDetailBuildersTests` T19 cases: card-03's fields map to the expected vCard lines, a card with no website has no `URL` line, commas and semicolons are escaped.

## 3. Card Details

- [ ] 3.1 Rewrite `CardDetailView` as `CardDetailView(cardID:repository:)` with the P09-S01 layout and D4 actions, D7 identifiers, inert star / Note / group row / note row with TODO markers; update `CardHolderView`'s destination. Verification: new `T26CardDetailActionsUITests.testT13CardDetailsLayout` (title, header name, the four actions, "Ungrouped", a "Note: " row, all three Sofia numbers and both emails, "Share Card"), and the layout checked against `P09-S01_card-details.png` in `docs/manual-checks/add-card-detail-actions.md`.

## 4. Edit

- [ ] 4.1 Add `CardUpdater` and the editing initializer of `EditCardView` (D5); wire "Edit" and the "•••" Edit item. Verification: `CardUpdaterTests` (values applied, blank becomes nil, id / images / raw OCR / groups / notes / createdAt kept); `T26…testT14EditCompanyPersists` (edit the company, Save, Card Details shows it, one row in CardHolder, still there after relaunch).

## 5. Delete

- [ ] 5.1 Add the row swipe actions, the "Reminder" alert and `CardHolderViewModel` delete; reload in `onAppear`; add Delete to the "•••" menu (D6). Verification: `T26…testT17DeleteFromRow` (Cancel keeps it, Delete Card removes it, gone after relaunch, last card leaves "No cards") and `testT17DeleteFromCardDetails`.

## 6. Share

- [ ] 6.1 Add `CardVCardFile` and the "Share Card" `ShareLink` (D4). Verification: `T26…testT19ShareCardOpensShareSheet` (the share sheet appears with a ".vcf" item) plus the 2.2 unit tests.

## 7. Approved test changes

- [ ] 7.1 Apply exactly the two edits listed in proposal.md "Tests that change" to `T12SaveCardUITests` and `T18PersistenceUITests`. Verification: both files pass, and the diff touches only those lines.

## 8. Verify

- [ ] 8.1 Record the manual check (screenshots of Card Details, swipe, alert, Edit, share sheet next to the reference) in `docs/manual-checks/add-card-detail-actions.md`.
- [ ] 8.2 Run the full suite: `xcodebuild test -project "CamCard Copy.xcodeproj" -scheme "CamCard Copy" -destination "platform=iOS Simulator,name=iPhone 17" -collect-test-diagnostics never -parallel-testing-worker-count 3`. Verification: `** TEST SUCCEEDED **`, 0 failures, and report the counts.
