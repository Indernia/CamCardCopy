# Proposal

## Why

The review of our own app (`reviews/own-app/report.md`, findings 1 and 3) found that a saved card is a dead end. Card Details shows the fields as plain text, with no way to edit, delete, call, email or share the card, and swiping a row in CardHolder opens the card instead of offering Delete. Card Details also hides the second phone number and second email that Edit Card showed and that are stored. CamCard's Card Details, its swipe actions and its delete dialog are now captured in recording `ScreenRecording_11-26-2026 11-55-24_1.MP4`, so they can be replicated instead of guessed.

## What Changes

- **Reference update (docs only).** Add the CamCard states seen in recording 11-55-24 to `reference/`: Card Details (P09-S01), the CardHolder row swipe actions (new P01-S13) and the delete reminder (P09-S05), with screenshots and state-diagram edges. The rows move from "Missing states" to "Captured states" in `observations.md`.
- **Card Details redesign (P09-S01).** Title "Card Details" with back, an inert star and a ••• button. A white header card with an initials avatar, name, job title and company, then the first phone number and the address. A row of four actions: "Phone", "Address", "Note", "Edit". The "Ungrouped" row and a "Note: …" row. Then every stored contact row with its type label ("Mobile", "Work Tel", "Work Email", plus website, company, job title and address), including the extra phones and emails, and a blue "Share Card" button at the bottom. The CC assistant panel is not replicated (AI, out of scope).
- **Calling, emailing, opening links (P09-S06, P09-S07, P09-S08, ASSUMPTION).** "Phone" and each phone row start a call through iOS; each email row opens a new mail; the website row opens the site; "Address" opens Maps on the stored address.
- **Edit a saved card (P09-S02, ASSUMPTION).** "Edit" (and Edit in the ••• menu) opens Edit Card filled with the saved values and image. Save updates the stored card and returns to Card Details with the new values; the raw OCR text, the groups, the notes and the creation date are kept.
- **Delete a card (P01-S13, P09-S05; P09-S04 ASSUMPTION).** Swiping a CardHolder row left shows "Note" and "Delete". Delete, and Delete in Card Details' ••• menu, shows CamCard's "Reminder" dialog; "Delete Card" removes the card (and its notes) and the list updates; "Cancel" keeps it.
- **Share Card (P09-S10, ASSUMPTION).** "Share Card" opens the iOS share sheet with the card as a vCard file named after the contact, carrying every stored field, both phones and both emails.
- Out of scope, kept inert with `TODO(P##-S##)`: the star, the "Note" action, the "Ungrouped" row and the "Note: …" row (next change, finding 4), the "Note" swipe action.

State IDs: P09-S01, P01-S13 (new), P09-S05 (observed in recording 11-55-24). ASSUMPTION: P09-S02, P09-S04, P09-S06, P09-S07, P09-S08, P09-S10.

Test IDs: T13 (view all fields and contact actions), T14 (edit after saving), T17 (delete), T19 (export as vCard), T10 (extra numbers and emails shown), T12 and T18 (changed assertions, below).

## Capabilities

### New Capabilities

- `card-detail`: what Card Details shows for a saved card and what the user can do from it and from a CardHolder row: contact actions, editing, deleting and sharing.

### Modified Capabilities

- `card-saving`: the requirement "Saved card appears in CardHolder and card detail" changes its T13 scenario from labelled plain fields to the Card Details layout.

## Impact

- Code: `Features/CardDetail/` (rewritten), `Features/CardHolder/CardHolderView.swift` and `CardHolderViewModel.swift` (swipe actions, delete, reload), `Features/EditCard/EditCardView.swift` (second entry point for a saved card), new `Features/CardDetail/` helpers for the vCard and contact rows. Storage is unchanged: `CardRepository.update` and `delete` already exist.
- `CardHolderView.swift` also has an uncommitted one-line edit from `fix-milestone-2-audit`; whichever merges second resolves it.

## Tests that change (needs user approval)

1. `CamCard CopyUITests/T12SaveCardUITests.swift`, the card-detail block after `row.tap()`: `XCTAssertTrue(app.staticTexts["Full Name"].waitForExistence(timeout: 5))` becomes a wait for the "Card Details" title; the note check `label BEGINSWITH 'Card Saved '` plus `contains("From: Taking photo")` becomes `label BEGINSWITH 'Note: '` plus `contains("From: Taking photo")`. The name, company, email and "Ungrouped" checks stay.
2. `CamCard CopyUITests/T18PersistenceUITests.swift`, `assertAveryDetail`: the "Full Name" wait becomes a wait for "Card Details"; `staticTexts["Met at the iOS conference."]` becomes the "Note: Met at the iOS conference." row; "Edit" is removed from the list of buttons that must not exist (`["Save", "Delete", "Export", "Sync"]` stays). The other checks stay.

## Out of scope

- The Note timeline, adding memos and the group picker (finding 4, next change).
- The star (favorites), Reminders, Save to Contacts as its own action, and the CC assistant panel.
- CardHolder list header changes ("All Cards N", Group, Manage, date headers) and the ••• on rows.
- The crop findings (2 and 5) and recognition changes.
