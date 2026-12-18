# <Series> video format — news-bulletin format

Standing spec for this series, generated from `config.yaml` at first
run. Where this file conflicts with an earlier decision, this file
wins. Fill every `<placeholder>` from the user's setup answers; delete
sections that do not apply (e.g. frameworks when disabled).

## 0. Bulletin structure — up to 10 minutes, story count by duration

- Total video no longer than 10 minutes. Story count is not fixed:
  include however many stories fill up to 10 minutes (aim close to,
  but under; minimum 5 on a quiet day — a hard floor; verify harder
  rather than padding with stale stories).
- Structure like normal news: a "Headlines" segment first (top 3
  stories, one short punchy hook each), then the body covers ALL
  stories in full, including the top 3 again. Nothing is intro-only.
- Title page: brand lockup (`<brand>` / `<division label>`),
  "HEADLINES", top 3 short headers (2–4 words, title case; shortest
  faithful version, max 5 words), each hook underneath (muted 40pt,
  indented), "and N more stories" when more than three stories,
  timestamp `DD MMM YYYY • <window_close> <tz>` (window closes
  `<window_close> <tz>`), disclaimer.
  - Displayed hook: shortened, complete sentence, ≤2 lines at 40pt;
    never truncate mid-sentence. Content ends ≤ H−150.
  - Narrated hook: may be longer than displayed; displayed is a
    faithful shortened form, no new claims.
- Spoken intro opens with the date, then the spoken disclaimer, then
  "Here are today's headlines." and the three hooks.
- Story openings: location intro, not numbers ("In <place> news";
  "Also in <place>" when the same place follows itself — same-place
  test uses the previous story's location even after a follow-up
  cue).
- 1.5s silence between every section, outgoing card held through the
  pause.

## 1. Follow-up rule

A previous-day story returns only as a follow-up with worthy updated
information: report only the update, label it (kicker
`STORY N • <LOCATION> • FOLLOW-UP`, caption `(follow-up)`, narration
"An update on [story]: …"). Window test uses the update's
first-published time. Nothing new → drop entirely.

## 2. Disclaimer

- On screen, every card: `<on_screen>`
- Spoken at start and end: `<spoken>`
- Caption: `<caption>`

## 3. Source bar, claim chip, background, and time on each story card

Background: one generated image per story as dimmed/blurred full-card
background, `<series colour>` gradient overlay, slow zoom, no
banner/badges, no text/logos/people in image, legible text, content
≤ H−150; plain-card fallback recorded if generation fails/illegible.
Source bar: `SOURCE  <primary source>  •  <D MMM HH:MM tz>` + claim chip
CONFIRMED/REPORTED/FOLLOW-UP per sourcing, no overlap (assert).
Chapters: description block from measured durations (0:00 Headlines,
per-story M:SS, Outro). Thumbnail: 1280×720 vague lead hook, brand +
date, delivered in package for initial/unlisted upload stage. Reels:
no chapters/thumbnail.

Publication name (not URL) + first-published time
(`D MMM • HH:MM <tz>`) on every story card. First-published time
only, verified inside the strict 24h window anchored on
`<window_close> <tz>` (inclusive open, exclusive close). Unverifiable
→ drop and replace. Multi-source stories: card shows the primary
source; caption lists all; package records what each added. Never
name a source not read. Overflow: trim body/chips or shorten header;
never silently drop a card body; assert content bottom ≤ H−150
counting real wrapped heights.

## 4. Research

Major outlets of each country plus industry-leading sites. Cover
search angles `<search_angles>` explicitly; broaden until covered.
Record research cutoff in the package. JUST IN markers for genuinely
new stories added on a freshness re-check (kicker, caption
`(just in)`, narration "Just in: …"); never both FOLLOW-UP and
JUST IN.

## 5. Sting

`<sting path / none>` — real licensed recording only, low under the
intro opening, fading as the body begins. Attribution in the
description: `<attribution>`. Note the asset in the package.

## 6. Narration

Newscaster style, key points only, never reading cards. Brand
pronunciation: `<brand pronunciation>` — if the brand is spoken,
write that form in the narration script (display keeps
`<brand>`). Analysis
labels never spoken as labels; no "The risk is… / The impact is…"
formula. Voice `<voice_id>` speed `<speed>`; fallback
`<fallback_voice_id>` for affected sections only, reported same day.
Reject clips whose reported voice ID differs from the request.
Per-section clips; card held for exact measured duration + 1.5s
pause. Script sections separated by `---`.

## 7. Outro

Closing cue first: outro section begins exactly "And that was the
last story for [Weekday], [D Month YYYY]." (edition date, configured
timezone; replaces "That is today's <topic> news." — never both),
then sources line, call to action, spoken disclaimer. Full videos
only, not reels. LIKE • COMMENT •
SUBSCRIBE on screen with brand/date/disclaimer. Synthesised fresh
every build; never reuse a stored outro clip.

## 8. Headers — title case

Capitalise each word except a/an/the, to/of/in/on/at/for, and/or/but.
Longer prepositions capitalised; verbs always capitalised; hyphenated
parts both capitalised; acronyms usual capitals; brand/division keep
configured capitalisation. Caption lines match card headers.

## 9. Analysis framework

`<risk-impact | swot | none>` — chips on every story card, each point
supported by reporting/company-reported information, never invented.
SWOT is macro-level for the field. Framework lines (from the
user's confirmed framework, `<framework name from config>`) only
when verified per `verify-framework-codes`; omit each
independently; never "unmapped" in public copy.

## 10. Sample first

Design/audio changes: show a still/clip sample for approval before a
full rebuild. Daily content is not a design change.

## 11. Title, caption, hashtags

Title: `<Series> News D MMM YYYY: <lead>, <second>, <third>` — title
case, ≤100 characters. Caption: hook line, numbered story list,
disclaimer, sources, sting attribution, hashtags. Standing hashtags
`<standing>`; location/framework hashtags gated independently.
Tags = hashtag words without `#`.

## 12. Production

1080×1920, 10 fps, libx264 veryfast, H.264 + AAC. Story card per
story; no presenter/footage. Trim keyframe-accurately (`-c copy`).

## 13. Verification checklist (gate — all must pass before delivery)

- ffprobe ≤10 min, 1080×1920; user-review gate: 1fps frames across
  every section inspected as a viewer (reveal order, no gap-then-fill,
  overlap/clipping/flicker/blank holds); reveal-phrase asserts +
  sorted reveal times in build scripts; gate result in package.
- Pause gaps ≤ −50 dBFS (middle 1.0s); sting intro-only (residual
  and correlation gates in `scripts/video_common.py`).
- Closing cue + outro CTA spoken: script outro begins with exact
  last-story cue (edition date), no duplicated lead-in; correlation
  ≥0.9 vs the day's fresh outro clip (cue included)
  (lag search) + speech presence; never claim un-done transcription.
- Source bar + claim chip + first-published time, background legibility
  (no text/logos/people or recorded fallback), chapters match measured
  durations, thumbnail vague-hook, chips, disclaimer on every card.
- Displayed hooks complete sentences ≤2 lines; content ≤ H−150.
- Title case, labels, ≤100-char title, caption hook first, no
  "unmapped" in public copy, framework audit in package if enabled.
- Figures: pulse PEAK == phrase end for every counter; estimates
  display "~" + currency; dated figures carry "reported as of
  [date]" in caption AND narration; unsourced figures excluded
  (a figure must be cited before it may be used); caption/
  description ≤5,000 characters, counted and recorded in the
  package. Timing from `SentenceTiming` only (sentence-level
  measured TTS; no whole-section estimates).

## 14. Delivery

Video file + script + package in `<output directory>`, presented to
the user with exact title/caption/hashtags. This spec contains no
uploading or publishing steps.

## Template timing, lockup and overlap guards

Use `scripts/video_common.py`; do not re-implement these per build.

- **Counters count only during the spoken number phrase** (`Counter`):
  counting occupies the last min(phrase duration, 1.5s) of the phrase
  window, value <10% at phrase start, lands exactly at phrase end,
  pulse peaks at land; call `assert_sync()`. Never start counting at
  card appearance and never use front-loaded ease-out — that shows
  most of the figure before narration speaks it.
- **Reveal timing from sentence-level measured TTS** (`SentenceTiming`):
  synthesise per sentence, measure each clip with ffprobe, interpolate
  only inside the containing sentence. Whole-section character-position
  estimates drift seconds and are banned. Phrase-exists and
  sorted-reveal asserts stay mandatory.
- **Approved lockup only** (`draw_lockup`): render the lockup
  exclusively from the config-pinned parameters captured from the
  user's approved sample at setup; never redraw or re-derive it
  per build. The gate keeps the mechanic generic: the lockup is
  used as-is and hash/compared against the approved sample.
- **Overlap assert**: `assert_no_overlap(boxes, padding=8,
  canvas=(W,H))` over every badge/chip/card/source-bar box before
  rendering.
- User-review gate addition: counter near-zero at phrase start and
  landed+pulsing at phrase end; lockup matches the approved sample.
