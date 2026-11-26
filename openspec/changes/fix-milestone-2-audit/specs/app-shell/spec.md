## MODIFIED Requirements

### Requirement: Tab navigation shell

The app SHALL present a tab bar labelled "Home", "CardHolder", "Tools" and "Settings" with a center scan button. Selecting Home, CardHolder, Tools or Settings SHALL show that tab's content. The center scan button SHALL be a button, not a fifth tab selection.

The tab bar SHALL match P00-S01: a white background, 10 pt labels, the selected tab's icon and label in `#1E1E1E` with a filled icon and a semibold label, unselected tabs in `#989898` with an outline icon, and a 44 pt round center scan button filled with the `#534EF6` to `#873EF6` gradient and a white camera symbol. Icons, labels and the scan button SHALL share a bottom edge about 35 pt above the screen bottom, as measured on P00-S01. Tab labels, accessibility identifiers and selection behavior SHALL NOT change.

#### Scenario: T01 — First launch opens the Home tab

- **WHEN** the app launches with an empty store
- **THEN** the Home tab is selected and the P00-S01 Home content is visible

#### Scenario: T21 — Tools and Settings open their observed tabs

- **WHEN** the user selects the Tools or Settings tab
- **THEN** that tab's inert placeholder content from P30-S01/P30-S02 or P10-S01 is shown
- **AND** no "Coming soon" text is rendered in either tab

#### Scenario: T22 — Selected tab is marked and the others are not

- **WHEN** the user selects each of Home, CardHolder, Tools and Settings in turn
- **THEN** only the selected tab button reports the selected state
- **AND** the labels "Home", "CardHolder", "Tools" and "Settings" stay visible

#### Scenario: T22 — Scan button keeps opening the camera

- **WHEN** the user taps the restyled center scan button
- **THEN** the card capture camera screen appears with Close (X)

#### Scenario: T22 — Tab bar matches P00-S01 (visual check)

- **WHEN** the tab bar is compared with P00-S01
- **THEN** the background is white, labels use the measured colors and size, the selected icon is filled and its label semibold, and the scan button shows the violet gradient

### Requirement: Home tab content and entries

The Home tab SHALL render the P00-S01 layout: a bell at the top left, a search bar reading "Search Card Holder", a crown and a stats icon at the top right, a two-card promo row reading "Speech to Text" / "AI Summary" and "High Accuracy" / "99.99% Accuracy", a "My Digital Card" section, the text "No cards yet. Create a new one!" shown on two lines broken after "yet.", and a "Create New Card" button. The header and promo row SHALL sit on the header tint and the "My Digital Card" section on a white sheet with rounded top corners, using the shared color and type tokens. The promo titles, promo subtitles and the search placeholder SHALL match the P00-S01 text heights within 0.5 pt (about 14 pt medium, 10 pt and 14 pt). The bell SHALL push "Messages" (P31-S01), the crown SHALL push "Upgrade Plans" (P21-S01) and "Create New Card" SHALL push "Create your card" step 1 (P33-S01). The search bar, the stats icon and both promo cards SHALL stay inert.

#### Scenario: T21 — Home shows the observed P00-S01 chrome

- **WHEN** the app launches
- **THEN** "Search Card Holder", "Speech to Text", "AI Summary", "High Accuracy", "99.99% Accuracy", "My Digital Card", "No cards yet. Create a new one!" and "Create New Card" are visible

#### Scenario: T21 — Home search is inert

- **WHEN** the user taps the "Search Card Holder" bar
- **THEN** no keyboard appears and no search field or results screen is shown
- **AND** the Home content remains visible

#### Scenario: T21 — Home stats icon and promo cards are inert

- **WHEN** the user taps the stats icon, the "Speech to Text" promo card or the "High Accuracy" promo card
- **THEN** no screen, menu, sheet or toggle appears (the stats destination was not captured — ASSUMPTION)
- **AND** the Home content remains visible

#### Scenario: T24 — Home bell opens Messages

- **WHEN** the user taps the Home bell
- **THEN** the "Messages" page (P31-S01) is pushed with a plain back control
- **WHEN** the user taps the back control
- **THEN** the Home content is visible again

#### Scenario: T24 — Crown opens Upgrade Plans

- **WHEN** the user taps the crown
- **THEN** the "Upgrade Plans" page (P21-S01) is pushed
- **AND** back returns to Home

#### Scenario: T24 — Create New Card opens step 1

- **WHEN** the user taps "Create New Card"
- **THEN** the "Create your card" page (P33-S01) is pushed
- **AND** back returns to Home

#### Scenario: T21 — Home placeholders use no CamCard artwork

- **WHEN** the Home tab is shown
- **THEN** the bell, crown, stats, promo and empty-state images are SF Symbols or plain shapes, not CamCard illustrations, logos or icons

#### Scenario: T24 — Home matches P00-S01 (visual check)

- **WHEN** Home is compared with P00-S01
- **THEN** the header tint, white sheet, card and pill positions, type sizes and colors are within about 2 pt and the design's measured values

### Requirement: CardHolder top bar with Messages entry

The CardHolder screen SHALL show a bell at the top left and a ⊕ at the top right as plain navy icons with no glass background, and the title "CardHolder" centered at the P01-S01 text height (about 20 pt), on the header tint. Tapping the bell SHALL push "Messages" (P31-S01).

#### Scenario: T24 — CardHolder bell opens Messages

- **WHEN** the user taps the CardHolder bell
- **THEN** the "Messages" page (P31-S01) is pushed
- **WHEN** the user taps the back control
- **THEN** CardHolder is shown again with its empty state or list

#### Scenario: T21 — Existing CardHolder behavior is unchanged

- **WHEN** the empty CardHolder screen is shown
- **THEN** "CardHolder", "Search", "Cards", "No cards" and the helper text are still visible
