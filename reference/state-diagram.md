# CamCard state diagrams

Source of truth for navigation. State names use underscores (P01_S01 = P01-S01 in `observations.md`). Transitions marked "not yet captured" are unverified. Transitions marked "inferred" were seen in a recording but the tap itself wasn't visible.

## Launch

```mermaid
stateDiagram-v2
  [*] --> P00_S04: first launch (fresh install)
  P00_S04 --> P00_S05: automatic (splash)
  P00_S05 --> P21_S02: Continue (inferred)
  P21_S02 --> P00_S01: X (inferred)
  P00_S01 --> P00_S06: automatic, first Home visit
  P00_S06 --> P00_S01: Ask App Not to Track / Allow
```

## Navigation shell

```mermaid
stateDiagram-v2
  [*] --> P00_S01: later launches, logged out
  P00_S01 --> P01_S01: tab CardHolder
  P01_S01 --> P00_S01: tab Home
  P00_S01 --> P30_S01: tab Tools
  P01_S01 --> P30_S01: tab Tools
  P30_S01 --> P10_S01: tab Settings
  P10_S01 --> P00_S01: tab Home
  P00_S01 --> P10_S01: tab Settings
  P00_S01 --> P31_S01: bell
  P31_S01 --> P00_S01: back
  P00_S01 --> P33_S01: Create New Card
  P00_S01 --> P21_S03: crown (inferred)
  P21_S03 --> P21_S01: X
  P21_S01 --> P00_S01: back
  P00_S01 --> P30_S04: Speech to Text tile
  P30_S04 --> P30_S05: Got it
  P30_S05 --> P00_S01: back
  P30_S01 --> P30_S02: Smart sync
  P30_S01 --> P16_S01: Help
  P30_S02 --> P16_S01: Help
  P16_S01 --> P30_S02: back
  P31_S01 --> P32_S01: Biz Tips
  P32_S01 --> P31_S01: back
  P33_S01 --> P33_S02: Continue
  P33_S02 --> P33_S03: Next step
  P10_S01 --> P20_S01: Sign in
  P10_S01 --> P11_S01: General
  P10_S01 --> P12_S01: Language setting
  P10_S01 --> P13_S01: Notifications
  P10_S01 --> P14_S01: Privacy Settings
  P10_S01 --> P15_S01: System permissions
  P10_S01 --> P16_S01: Help and Feedback
  P10_S01 --> P17_S01: Recommend to Friends
  P10_S01 --> P18_S01: About
  P18_S01 --> P10_S01: back
  P10_S01 --> P19_S01: Personal Information Collection Checklist
```

## CardHolder

```mermaid
stateDiagram-v2
  P01_S01 --> P01_S02: first card saved (via P06 Done)
  P01_S02 --> P01_S03: more cards saved
  P01_S03 --> P01_S12: pull down to sync, logged out
  P01_S12 --> P01_S03: Cancel
  P01_S12 --> P20_S01: Sign in (not yet captured)
  P01_S02 --> P09_S01: tap card row
  P01_S03 --> P09_S01: tap card row
  P09_S01 --> P01_S03: back
  P01_S03 --> P01_S13: swipe row left
  P01_S13 --> P09_S05: Delete
  P09_S05 --> P01_S03: Cancel
  P09_S05 --> P01_S03: Delete Card, cards remain
  P09_S05 --> P01_S01: Delete Card, last card (not yet captured)
```

## Scan flow

```mermaid
stateDiagram-v2
  P00_S01 --> P02_S03: center scan button, first time
  P01_S01 --> P02_S03: center scan button, first time
  P02_S03 --> P02_S01: Allow (inferred)
  P02_S03 --> P02_S04: Don't Allow (not yet captured)
  P00_S01 --> P02_S01: center scan button
  P01_S01 --> P02_S01: center scan button
  P02_S01 --> P00_S01: X
  P02_S01 --> P01_S01: X, scan started from Home (unverified)
  note right of P02_S01 : opens in the last used mode (Basic or High Accuracy)
  P02_S01 --> P02_S02: tap High Accuracy
  P02_S02 --> P02_S01: tap Basic
  P02_S01 --> P02_S05: card in frame
  P02_S02 --> P04_S02: capture
  P04_S02 --> P05_S05: recognition done (~8 s)
  P02_S02 --> P02_S07: capture, logged out, after free High Accuracy use (inferred)
  P02_S07 --> P02_S01: Switch to Basic Scan
  P02_S07 --> P20_S01: Sign In (not yet captured)
  P02_S01 --> P03_S03: Album, first time
  P03_S03 --> P03_S07: Select Photos
  P03_S07 --> P03_S01: confirm selection
  P03_S03 --> P03_S04: Don't Allow (not yet captured)
  P03_S03 --> P03_S05: Allow Full Access (not yet captured)
  P02_S01 --> P03_S01: Album (limited access)
  P03_S01 --> P03_S02: back
  P03_S01 --> P02_S01: Cancel
  P02_S01 --> P04_S01: capture, no card detected
  P02_S05 --> P05_S02: capture, card detected (Basic, no progress screen)
  P04_S01 --> P05_S01: Continue saving
  P04_S01 --> P02_S01: Cancel saving (not yet verified)
  P05_S01 --> P02_S01: Retake
  P05_S02 --> P05_S06: crop button on card image
  P05_S06 --> P05_S02: Done
  P05_S06 --> P05_S02: Cancel (not yet captured)
  P05_S01 --> P06_S01: Save
  P05_S02 --> P06_S02: Save
  P05_S05 --> P06_S03: Save (feedback sheet over Card Saved)
  P06_S03 --> P06_S02: dismiss sheet (inferred)
  P06_S01 --> P07_S01: Group
  P06_S01 --> P08_S01: Note
  P06_S01 --> P21_S01: Sync / Export (premium)
  P06_S01 --> P02_S01: Take the next
  P06_S01 --> P01_S02: Done (not yet captured)
  P06_S02 --> P01_S02: Done, first card
  P06_S02 --> P01_S03: Done, later cards
```
