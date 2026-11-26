# States: ScreenRecording_11-26-2026 11-19-32_1.MP4

Real CamCard app (fresh install, logged out), recorded 2026-11-26 11:19–11:23, 3:47. Triggers are inferred from what changed on screen (no taps shown, no narration used) unless noted. Frames are in `frames/`. Scroll positions and repeated frames of one state are grouped.

| # | Time | Frame | State | Transition in | Notes |
|---|---|---|---|---|---|
| 1 | 00:00 | 01 | — | — | iOS Home Screen, CamCard icon tapped (noise) |
| 2 | 00:01 | 02 | **P00-S04** splash (new) | app launch | White screen, CAMCARD logo |
| 3 | 00:03 | 03 | **P00-S05** onboarding (new) | automatic | "Transcribe and summarize every conversation", page dots, Continue |
| 4–6 | 00:06 | 04 | **P21-S02** first-launch paywall (new) | Continue *(inferred)* | "Secured with App store", X, carousel "Unlimited Card Scanning", "3 days free, then $79.99/yr" (selected) / "$54.99 for first year", Continue, Terms/Privacy |
| 7 | 00:08 | 07 | P00-S01 | X on paywall *(inferred)* | Home, logged out |
| 8 | 00:10 | 08 | **P00-S06** tracking prompt (new) | automatic on first Home | iOS ATT alert "Allow "CamCard" to track…", Ask App Not to Track / Allow |
| 9 | 00:13 | 09 | P00-S01 | Ask App Not to Track *(inferred)* | |
| 10–12 | 00:16 | 10 | P01-S01 ↔ P00-S01 | tab CardHolder, tab Home, tab CardHolder | |
| 13 | 00:20 | 13 | P30-S01 | tab Tools | Tools › Recommend, Help (?) top right |
| 14 | 00:21 | 14 | P10-S01a | tab Settings | |
| 15 | 00:23 | 15 | P00-S01 | tab Home | |
| 16 | 00:24 | 16 | P31-S01 | bell | Messages, title "Not logged in", one Biz Tips row |
| 17 | 00:26 | 17 | P32-S01 | Biz Tips row | "Welcome To CamCard" |
| 18–19 | 00:27 | 18, 19 | P31-S01 → P00-S01 | back, back | |
| 20 | 00:35 | 20 | **P02-S03** camera permission prompt | center scan button (on CardHolder tab, see strip) | iOS alert "Allow "CamCard" to access your camera?" "To take photos of business cards, we request your allowance for accessing your camera", Don't Allow / Allow. Shown over CardHolder |
| — | 00:36 | extra_t00m36.5s | P02-S01 | Allow *(inferred)* | Camera Basic/Single, new hint chip "Place card vertically in frame", counter 0 → 5 once loaded |
| — | 00:38 | extra_t00m38.5s | **P02-S05** card in frame | card held in frame | No live boundary overlay drawn. Whether it auto-captured or the shutter was tapped can't be told |
| 21 | 00:41 | 21 | (capture) | capture | Frozen captured card, shutter greyed. No "Card area not found" alert, no progress screen in Basic mode |
| 22–37 | 00:42 | 22 | **P05-S02** edit card recognized | automatic, < 1 s | Retake / Edit Card / Save. Full Name "Daniel Ofkafor" (OCR error on "Okafor"), Mobile, Work Email, Department "Licensed Electrician", company "Okafor Electric", address block (Street2, Work, City, State, Postcode, Country and Region), Edit More Info, Add Backside, Cards autosaved to Contacts Off, Improve Recognition. 22–37 are scroll positions |
| 38–40 | 01:07 | 38 | **P05-S06** crop adjust | crop button on card image *(inferred)* | Black screen, Cancel / Done, card photo with 8 blue drag handles |
| 41 | 01:13 | 41 | (processing) | Done | Cropped card shown rotated upright, then returns |
| 42–43 | 01:17 | 42 | P05-S02 | automatic | Card image now cropped. Tooltip "New image trimming function" on the crop button |
| 44–45 | 01:24 | 44 | **P06-S02** card saved recognized | Save | Card Saved: thumbnail + "Daniel Ofkafor" ›, Group, Note, Sync (crown), Export (crown), Take the next, CC assistant panel with three suggested questions (45 = panel expanded) |
| 46 | 01:37 | 46 | **P01-S02** cardholder one card | Done | "All Cards 1", Group, Manage, date header "2026-11-26", row: thumbnail, "Daniel Ofkafor", ••• |
| — | 01:51 | strip | P02-S02 | center scan button | Camera opens in **High Accuracy** (last mode kept), Batch / Single only, counter 5 |
| 47–54 | 01:52 | 47, 49, 51 | **P04-S02** recognizing | capture | Dimmed captured card with animated icon, three phases: "Scanning image" → "Identifying with AI" → "Enriching lead" (~8 s total) |
| 55–62 | 02:05 | 55 | **P05-S05** multiple contacts | automatic | Sofia Marchetti: Mobile, Work Tel, Work Fax, 2 × Work Email, Company, Job Title, Home Page, address split into Street / City / State / Postcode, "Sort by Company ALPINE FREIGHT LOGISTICS". Scroll positions |
| 63 | 02:24 | 63 | **P06-S03** recognition feedback sheet (new) | Save | Over Card Saved: "Has the new AI recognition feature improved the scan accuracy?" 4 radio options, "Other reasons" field, Submit (disabled) |
| 64 | 02:28 | 64 | P06-S02 | sheet dismissed *(inferred: swipe down)* | Sofia Marchetti card saved |
| 65 | 02:30 | 65 | **P01-S03** cardholder several cards | Done | "All Cards 2", one date header, newest first: Sofia Marchetti (title + company), Daniel Ofkafor |
| 66 | 02:32 | 66 | **P01-S12** sync sign-in reminder (new) | pull down on list | "Pull down to sync data / Last Synced Never", alert "Reminder: To access data across multi devices, please sign in", Cancel / Sign in |
| 67 | 02:35 | 67 | P01-S03 | Cancel | |
| 68–69 | 02:37 | 68, 69 | P30-S01 → P30-S02 | tab Tools, Smart sync | |
| 70 | 02:42 | 70 | P16-S01 | Help (top right of Tools) | Help and Feedback: Most Asked Questions, Question Categories, Contact Us |
| 71 | 02:44 | 71 | P30-S02 | back | |
| 72–76 | 02:45 | 72, 73, 74 | P10-S01a → P10-S01b → P18-S01 → back | tab Settings, scroll, About, back, scroll up | About shows CamCard 8.66.0.2611131912 (was 8.65.0 on 2026-11-05) |
| 77 | 02:54 | 77 | **P00-S02** home after save | tab Home | Unchanged: still "My Digital Card / No cards yet. Create a new one!" with 2 cards saved |
| 78 | 02:57 | 78 | **P30-S04** AI Templates popup (new) | Speech to Text tile | Sheet "New Feature / AI Templates Are Here!", Got it, over AI Transcription |
| 79 | 02:58 | 79 | **P30-S05** AI Transcription (new) | Got it | Live Transcription, Import Audio, Transcription History (sample note) |
| 80 | 03:00 | 80 | P00-S01 | back | |
| 81 | 03:02 | 81 | P02-S01 | center scan button | Toast "Basic Scanner / Quick Info Extract" when switching to Basic; "High Accuracy / No need to proofread" when switching back. Counter now 4 |
| 82 | 03:07 | 82 | P00-S01 | X | |
| 83 | 03:10 | 83 | **P02-S07** High Accuracy sign-in sheet (new) | scan button, then High Accuracy capture *(inferred)* | Sheet "Sign in to CamCard / Sign in to securely back up your data and unlock high-accuracy AI Batch Scan", Sign In, Switch to Basic Scan, X |
| 84 | 03:11 | 84 | P02-S01 | Switch to Basic Scan | Hint "Please move lens closer to card" now also in Basic |
| 85 | 03:14 | 85 | **P03-S03** photo permission prompt | Album | iOS alert "Allow "CamCard" to access your photo library?", Select Photos / Allow Full Access / Don't Allow |
| 86 | 03:18 | 86 | **P03-S07** iOS limited photo picker (new) | Select Photos | System picker "This app will have access to the photos you select", "Limited Access to Your Library" card, Photos / Collections, ✓ |
| 87 | 03:22 | 87 | P03-S01 | ✓ (confirm selection) | |
| — | 03:24 | strip | P02-S01 | Cancel | |
| 88 | 03:26 | 88 | P01-S03 | X on camera *(inferred)* | Lands on CardHolder even though this scan started from Home *(unverified)* |
| 89 | 03:29 | 89 | P00-S01 | tab Home | |
| 90 | 03:31 | 90 | P31-S01 (loading) | bell | Skeleton loading placeholder, then back |
| 91 | 03:34 | 91 | **P21-S03** limited-time offer popup (new) | crown on Home *(inferred)* | Over Upgrade Plans: "Limited time offer", $24.99 ($2.08/mo) 50% off, countdown, Continue, X |
| 92–93 | 03:38 | 92, 93 | P21-S01 | X on popup | Upgrade Plans carousel (High Accuracy, No Ads, Export, Sync with CRMs), PRO / Premium tabs, 12 Months $24.99 / 1 Month $9.99 / 12 Months $49.99 |
| 94 | 03:46 | 94 | P00-S01 | back | |
