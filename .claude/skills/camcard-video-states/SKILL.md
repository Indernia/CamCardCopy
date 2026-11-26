---
name: camcard-video-states
description: Cut a screen recording into its distinct screens and check them against the CamCard reference state diagram (reference/state-diagram.md). Use when the user gives a video of the real CamCard app (to confirm and fill in missing states and transitions in the reference) or a video of a student's CamCard clone (to review which reference states and transitions it covers). Triggers on a video file (.mov, .mp4) plus words like state diagram, states, transitions, review, check, walkthrough, screen recording.
---

# CamCard video → states

The reference is always ours: `reference/state-diagram.md` (navigation), `reference/observations.md` (state IDs, descriptions, scope, missing-states table) and `reference/screenshots/` (one PNG per captured state). Every video is judged against these. A student's own diagram is never the yardstick.

## Step 1: pick the mode

- **Reference mode**: the video shows the real CamCard app. Goal: confirm and extend the reference files.
- **Review mode**: the video shows someone's clone (a student's, or ours). Goal: a report of how it matches the reference. The reference files are read-only in this mode.

If it isn't clear which app the video shows, look at the first frames, then ask.

## Step 2: extract screens

```bash
python3 .claude/skills/camcard-video-states/scripts/extract_states.py "<video>" "<out_dir>" --refs reference/screenshots
```

- Reference mode `out_dir`: `reference/video-captures/<video-name>/`
- Review mode `out_dir`: `reviews/<student-or-app-name>/`

Output: `frames/` (one full-res PNG per stable screen), `contact-sheet-N.png`, `timeline.md`, `timeline.json`. The script keeps a screen only if it stays still for `--min-hold` seconds (default 0.5). If the person tapped through quickly and screens are missing, rerun with `--min-hold 0.25`. Use `--fps 8` for fast recordings.

Then **look at every contact sheet**, and open single frames wherever the details matter (titles, toggles, button labels, alerts). The `timeline.md` reference match is a pixel-similarity hint, not an answer:
- same app at the same resolution: dist < 0.05 is usually the same state; distinct reference states are ≥ 0.06 apart
- a clone will rarely score low even when it's the right state, so in review mode match by content (title, controls, layout), using the observations.md description as well as the screenshot
- camera screens show a live feed, so their distance is always high

## Step 3: label each screen

For each stable screen, decide:
1. **State ID**: an existing captured ID; a planned ID from the "Missing states" table in observations.md (use that ID, don't invent a new one); or, if it's truly new, the next free `S##` on the right page (P00–P09 core, P10–P21 settings/login/paywall, P30–P33 tools/messages/digital card). Scroll positions of one screen are the same state (`P10-S01a`, `P10-S01b` style).
2. **Transition** from the previous screen: what was tapped. Taps don't appear in iPhone recordings, so infer the trigger from what changed (new title, sheet appearing, tab highlight moving), or from the user's narration if they gave it. Mark inferred triggers as *(inferred)*. `same_as` in the timeline means the user came back to a screen they'd already seen: usually a back, Cancel, or Done.
3. Skip pure noise: the Home Screen, Control Center, the recording banner, keyboard-only changes on the same screen.

Write the labelled sequence as a table in `<out_dir>/states.md` (#, time, frame, state ID, transition in, notes) before changing anything else.

## Step 4a: reference mode, update the reference

Show the user a summary first (new states, newly confirmed transitions, corrections), then on their OK:
- `state-diagram.md`: add new states and edges in the right diagram (shell / scan / …). Remove "(not yet captured)" and "(not yet verified)" from edges the video confirms. If the video contradicts an edge, fix it and say so in the summary.
- `observations.md`: move each newly seen state from "Missing states" to "Captured states", with the screenshot file, the source capture (`<video name> mm:ss`), the state description in the same style as the existing rows, and the scope from the missing row. Add any behavioral findings and close any open questions the video answers.
- `screenshots/`: copy the frame as `P##-S##_short-name.png` (the planned filename if there is one). Never overwrite an existing screenshot without asking.

## Step 4b: review mode, write the report

Write `reviews/<name>/report.md`. Do not touch `reference/`.

1. **Summary**: X of Y In/Partial-scope reference states seen; transitions matched; top 3 issues.
2. **State coverage**: one row per reference state with scope In or Partial (from observations.md, including missing-table rows that are in scope): seen? (frame link), matches / differs (what: wrong title, missing control, different wording, wrong order of fields), or not shown in the video. "Not shown" is different from "missing": the video may just not have gone there. Say so.
3. **Transitions**: for each reference edge between in-scope states that the video could have shown: matches / goes somewhere else / missing. Then the clone's edges that the reference doesn't have.
4. **Extra screens**: screens that map to no reference state.
5. **Out-of-scope states** present in the clone: list only, no penalty.

Keep judgements tied to frames (`frames/07_t00m09.5s.png`) so the reader can check them.

## Recording tips to pass on

- Pause about 1 s on every screen, including before and after alerts and sheets.
- One flow per clip (shell / scan / settings) keeps transitions clean.
- To show taps in the Simulator: `defaults write com.apple.iphonesimulator ShowSingleTouches 1`, then restart the Simulator. On a real iPhone, saying the button names aloud helps.
- Record the dismissals on purpose (swipe down, tap outside, Cancel): they're the usual gaps in a diagram.
