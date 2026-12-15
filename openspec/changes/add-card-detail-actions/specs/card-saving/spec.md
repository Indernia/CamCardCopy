# Spec Delta

## MODIFIED Requirements

### Requirement: Saved card appears in CardHolder and card detail

The CardHolder list (T12) and Card Details (T13) SHALL render the saved card: the list with the existing row, and Card Details with the layout in the `card-detail` capability (header with name, job title and company, the "Ungrouped" group row and a "Note: " row for the auto-created note). A card with a nil name SHALL show a placeholder label, not an invented name.

#### Scenario: T12 — CardHolder lists the saved card

- **WHEN** the user opens CardHolder after saving
- **THEN** the saved card appears in the list with its image thumbnail
- **AND** its stored name and company are shown when present

#### Scenario: ASSUMPTION — An image-only card has no invented name (P01-S02 not captured)

- **WHEN** a saved card has a nil name
- **THEN** CardHolder shows a placeholder label for it
- **AND** no name is displayed or stored

#### Scenario: T13 — Card detail shows the saved card

- **WHEN** the user opens the saved card from CardHolder
- **THEN** "Card Details" shows the card image and each non-empty stored field
- **AND** the group row reads "Ungrouped" and the note row starts with "Note: " and contains the auto-created note's "From: " line
