## MODIFIED Requirements

### Requirement: Settings pages are inert visual copies

Every page opened from Settings SHALL show the observed text and layout of its screenshot. It SHALL NOT sign in, register, purchase, restore purchases, share, rate, open links, change system settings or use the network. Toggles SHALL show their observed state and SHALL NOT change when tapped. They SHALL look like the P11-S01 switch: about 51×31 pt, off track `#E9E9EB`, white knob, not dimmed. Tappable-looking rows and buttons SHALL open nothing. Each page SHALL show the plain "‹" back control, which returns to Settings, and SHALL hide the tab bar.

#### Scenario: T25 — Controls on Settings pages do nothing

- **WHEN** the user taps any row, button, link or toggle on a Settings page other than "‹"
- **THEN** no new screen, sheet, alert, keyboard or system prompt appears
- **AND** every toggle keeps its observed state

#### Scenario: T25 — Back returns to Settings

- **WHEN** the user taps "‹" on any Settings page
- **THEN** the Settings root is shown and the tab bar is visible again

#### Scenario: T25 — Switches match P11-S01 (visual check)

- **WHEN** a Settings page with toggles is compared with P11-S01
- **THEN** each switch is about 51×31 pt with an `#E9E9EB` off track and a white knob
