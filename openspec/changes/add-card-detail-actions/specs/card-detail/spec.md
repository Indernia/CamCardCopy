# Spec Delta

## Purpose

Card Details is where a saved business card is read and acted on: it shows every stored field and lets the user call, email, open, edit, delete and share the card, matching CamCard's observed Card Details and CardHolder swipe actions.

## ADDED Requirements

### Requirement: Card Details layout (P09-S01)

Opening a saved card from CardHolder SHALL show a page titled "Card Details" with a back control, an inert star and a "•••" control. Below the card image it SHALL show a header with an initials avatar, the stored name, job title and company, the first stored phone number and the stored address, then four actions labelled "Phone", "Address", "Note" and "Edit", a group row showing the card's group ("Ungrouped" by default), a row starting "Note: " for the latest note, one row per stored contact value, and a "Share Card" button. Empty fields SHALL NOT be shown or replaced by invented values. The AI assistant panel SHALL NOT be shown.

#### Scenario: T13 — Card Details shows the saved card

- **WHEN** the user taps a saved card in CardHolder
- **THEN** "Card Details" is shown with the card's name, job title and company in the header
- **AND** "Phone", "Address", "Note", "Edit" and "Share Card" are shown
- **AND** the group row reads "Ungrouped"

#### Scenario: T13 — Auto-created note row

- **WHEN** the card's latest note is the one created on save from a photo-library import
- **THEN** the note row reads "Note: " followed by the save date and "From: Importing photo"

#### Scenario: ASSUMPTION — Initials avatar

- **WHEN** the stored name is "Daniel Okafor"
- **THEN** the avatar shows "DO"
- **AND** a card without a name shows a placeholder avatar and no invented initials

### Requirement: Every stored contact value is listed with its type (P09-S01, T10)

Card Details SHALL list each stored phone number and email, including the extra ones, with its type label: the mobile number as "Mobile", the other phone numbers as "Work Tel" and the emails as "Work Email". It SHALL also list the stored website, company, job title and address.

#### Scenario: T10 — Extra numbers and emails are shown

- **WHEN** a card is saved with mobile +1 (415) 555-0123, phones +1 (415) 555-0198 and +1 (415) 555-0199, and emails s.marchetti@alpinefreight.example and orders@alpinefreight.example
- **THEN** Card Details shows all three numbers, the first labelled "Mobile" and the others "Work Tel"
- **AND** both emails labelled "Work Email"

### Requirement: Contact actions (P09-S06, P09-S07, P09-S08, ASSUMPTION)

Tapping "Phone" or a phone row SHALL hand that number to iOS to start a call. Tapping an email row SHALL open a new email to that address. Tapping the website row SHALL open the website. Tapping "Address" SHALL open Maps searching for the stored address; with no stored address it SHALL do nothing.

#### Scenario: ASSUMPTION — T13 Phone action

- **WHEN** the user taps "Phone" on a card whose mobile is +1 (312) 555-0187
- **THEN** a call to +1 (312) 555-0187 is requested from iOS

#### Scenario: ASSUMPTION — T13 Email row

- **WHEN** the user taps the "Work Email" row dan.okafor@mailbox.example
- **THEN** a new email to dan.okafor@mailbox.example is requested from iOS

### Requirement: Editing a saved card (P09-S02, ASSUMPTION)

"Edit", in the action row and in the "•••" menu, SHALL open Edit Card filled with the card's stored values and image. Saving SHALL update the stored card and return to Card Details showing the new values. Editing SHALL keep the card's raw OCR text, images, groups, notes and creation date, and SHALL NOT create a second card.

#### Scenario: T14 — Editing the company is saved

- **WHEN** the user taps "Edit", changes the company to "Okafor Electric Ltd" and taps "Save"
- **THEN** Card Details shows "Okafor Electric Ltd"
- **AND** CardHolder still lists exactly one card for that person
- **AND** the change is still there after the app is relaunched

#### Scenario: ASSUMPTION — Leaving Edit without saving

- **WHEN** the user opens Edit and goes back without saving
- **THEN** the stored card is unchanged

### Requirement: Deleting a card (P01-S13, P09-S05)

Swiping a CardHolder row to the left SHALL reveal a "Note" action and a red "Delete" action. "Delete", and "Delete" in Card Details' "•••" menu (ASSUMPTION), SHALL show an alert titled "Reminder" with the message "The business cards have not been synced yet. The data will not be restored once deleted. Confirm to delete the card?" and the buttons "Cancel" and "Delete Card". "Delete Card" SHALL remove the card and its notes and return to an updated CardHolder; "Cancel" SHALL keep the card.

#### Scenario: T17 — Delete from the row

- **WHEN** the user swipes a row left, taps "Delete" and then "Delete Card"
- **THEN** the card is no longer listed
- **AND** it is still gone after the app is relaunched

#### Scenario: T17 — Cancel keeps the card

- **WHEN** the user swipes a row left, taps "Delete" and then "Cancel"
- **THEN** the card is still listed

#### Scenario: ASSUMPTION — Delete from Card Details

- **WHEN** the user taps "•••", "Delete" and then "Delete Card" in Card Details
- **THEN** CardHolder is shown without the card

#### Scenario: T17 — Deleting the last card

- **WHEN** the only saved card is deleted
- **THEN** CardHolder shows "No cards"

### Requirement: Sharing a card as a vCard (P09-S10, ASSUMPTION)

"Share Card" SHALL open the iOS share sheet with one vCard file for the card. The vCard SHALL contain every stored field (name, company, job title, all phone numbers with their types, all emails, website and address) and nothing that is not stored.

#### Scenario: T19 — vCard field mapping

- **WHEN** card-03 is saved with its recognized values and shared
- **THEN** the vCard has the name, company, job title, the three phone numbers (the first as a cell number), both emails, the website and the address
- **AND** a card without a website produces no website line

#### Scenario: T19 — Share sheet opens

- **WHEN** the user taps "Share Card"
- **THEN** the iOS share sheet opens with a ".vcf" file named after the contact
