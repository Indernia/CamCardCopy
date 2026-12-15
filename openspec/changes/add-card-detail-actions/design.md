# Design

## Context

See proposal.md for why. Today `CardDetailView` receives a `CardRecord` value pushed by `CardHolderView`'s `navigationDestination(for: CardRecord.self)` and renders labelled `Text` rows; it has no repository, so it can't edit, delete or refresh. `CardRepository` already has `update(_:)` and `delete(id:)` (T18-U3, T18-U4), and SwiftData deletes a card's notes by cascade. `EditCardView` is only built from a `ScannedCardImage` plus a `CardSaver` in `ScanFlowView`. Nothing builds a vCard or opens a URL.

CamCard evidence for this change: recording `ScreenRecording_11-26-2026 11-55-24_1.MP4` (Card Details at 00:57 and 01:22, swipe actions at 01:02, delete reminder at 01:03 and 01:06). The "•••" menu, the Edit screen and what the contact taps do were not observed.

## Goals / Non-Goals

**Goals:** the P09-S01 layout with working Phone, Address, Edit, Share Card, contact rows and Delete; swipe-to-delete in CardHolder; editing a saved card in place.

**Non-Goals:** Note timeline and group picker (next change); visual changes to the CardHolder list itself; any change to storage, recognition or the scan flow.

## Decisions

### D1. Reference first

Task 1 adds P09-S01, P01-S13 and P09-S05 to `reference/` from the recording, using the camcard-video-states skill's reference mode (frames copied as `P09-S01_card-details.png`, `P01-S13_row-swipe-actions.png`, `P09-S05_delete-reminder.png`; `observations.md` rows; state-diagram edges CardHolder → P09-S01, P01-S13 → P09-S05 → P01). The spec quotes those captures, so they must exist in `reference/` before the code is checked against them.

### D2. Card Details owns a live record

`CardDetailView(cardID:repository:)` replaces `CardDetailView(card:)`. It loads the record by id on appear and after Edit, so it always shows stored values. `CardHolderView` keeps pushing `CardRecord` values (the `navigationDestination` signature is unchanged) and passes `record.id` and its repository. Alternative considered: a shared observable store; rejected as larger than needed.

### D3. Pure builders for rows, URLs, note row and vCard

New `nonisolated` value types in `Features/CardDetail/`, all unit-tested without UI:
- `CardContactRows.rows(for: CardRecord) -> [CardContactRow]`: phones (mobile "Mobile", then `phone` and `extraPhones` as "Work Tel"), emails (`email` then `extraEmails`, "Work Email"), then website, company, job title, address. Empty values are skipped.
- `ContactActionURL`: `tel:` with digits and a leading `+` only, `mailto:`, the website with `https://` added when there is no scheme, and `http://maps.apple.com/?q=` with the encoded address. Returns `nil` for an empty value.
- `CardNoteRow.text(for: [NoteRecord]) -> String?`: the latest note by `createdAt`. An auto note ("Card Saved <yyyy-MM-dd HH:mm>\nFrom: <source>") becomes "Note: <M/d/yyyy> From: <source>", as observed ("Note: 11/26/2026 From: Other"); any other note becomes "Note: " plus its first line (ASSUMPTION).
- `CardVCard.make(from: CardRecord) -> String`: vCard 3.0 with `FN`/`N`, `ORG`, `TITLE`, `TEL;TYPE=CELL` for the mobile, `TEL;TYPE=WORK,VOICE` for the others, `EMAIL;TYPE=INTERNET,WORK` for each email, `URL`, `ADR;TYPE=WORK` with the address in the street part; values escaped per RFC 2426. A line is written only for a stored value.

### D4. Actions use the SwiftUI environment

Phone, the contact rows, Address and the website use `@Environment(\.openURL)` with D3's URLs. "Note", the star, the group row and the note row stay inert with `TODO(P08-S01)` / `TODO(P07-S01)`. Share Card is a `ShareLink` over a `Transferable` `CardVCardFile` whose `FileRepresentation` writes `<name or "Card">.vcf` to the temporary directory (UTType `.vCard`).

### D5. Edit reuses Edit Card

`EditCardView` gets a second initializer, `init(editing record: CardRecord, updater: CardUpdater, onCancel:onSaved:)`, backed by a private mode enum. It seeds the same `@State` fields from the record, shows the stored processed (else original) image, and replaces "Retake" with "Cancel" (ASSUMPTION). The scan-flow initializer and its behavior are unchanged. New `CardUpdater` (next to `CardSaver`) applies `EditedCardValues` to the stored record with the same blank-to-nil rule and calls `repository.update`, keeping `id`, images, `rawOCRText`, `groups`, `notes` and `createdAt`. Card Details presents it with `fullScreenCover`, as the scan flow does, and reloads on save.

### D6. Delete from the row and from "•••"

`CardHolderView`'s rows get `.swipeActions(edge: .trailing, allowsFullSwipe: false)` with a destructive "Delete" and a grey "Note" (inert, `TODO(P08-S01)`). Both entry points set a pending card on `CardHolderViewModel` / Card Details state and show one shared `.alert("Reminder", …)` with "Cancel" and a destructive "Delete Card". Confirming calls `repository.delete(id:)`; Card Details then dismisses. `CardHolderView` reloads in `onAppear` (today only in `.task`), so the list is current after a pop or a delete. The "•••" control is a `Menu` with "Edit" and "Delete" (ASSUMPTION; CamCard's menu was not captured).

### D7. Identifiers

`cardDetail` (page), `cardDetail.phone`, `cardDetail.address`, `cardDetail.note`, `cardDetail.edit`, `cardDetail.more`, `cardDetail.share`, `cardDetail.groupRow`, `cardDetail.noteRow`, `cardDetail.contact` (each contact row), `card.row` (unchanged), swipe buttons by their labels.

### Unchanged interfaces

`CardRepository`, `CardRecord`, `NoteRecord`, `GroupRecord`, `CardSaver`, `EditedCardValues`, `ScanFlowView` and `EditCardView`'s existing initializer, `CardHolderRow`, `CardHolderSearch`, `navigationDestination(for: CardRecord.self)`.

## Risks / Trade-offs

- The simulator has no Phone or Mail app, so UI tests can only check that the actions exist and don't crash; the URLs are proved by unit tests.
- `.swipeActions` on a `List` row that is a `NavigationLink` works, but a short drag can still open the card; the UI test uses a full-width left swipe.
- `CardHolderView.swift` has an uncommitted one-line edit from `fix-milestone-2-audit` on `main`. The implementing worktree branches from `origin/main`, so the merge of whichever lands second resolves one small conflict.
- `origin/main` is 2 commits behind local `main` (the milestone 2 audit plan and the reference update). Those must be pushed before the worktree is created, or the agent won't see the reference captures.
