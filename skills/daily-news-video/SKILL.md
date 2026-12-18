# Daily news video

Produce a daily news-bulletin video (vertical 1080×1920, up to
10 minutes) on the user's configured topic: research fresh stories,
write and narrate a bulletin, render designed cards, verify the
result, and deliver the video file plus a title/caption/hashtag
package. **This skill ends at delivery of the verified file and
package — it never uploads or publishes anything.** Publishing is the
user's own step, on their platform of choice.

## First run: setup interview (no config yet)

If `config.yaml` does not exist next to this skill (or in the user's
project directory), interview the user before doing anything else.
Ask in a small number of grouped questions, offer sensible defaults,
and save the answers to `config.yaml` (see
`templates/config.example.yaml` for every key). Never invent answers
for brand or topic.

Ask for:

1. **Brand** — brand/parent name (e.g. "Example News"), division or
   topic label shown under it (e.g. "TECHNOLOGY"), exact
   capitalisation to preserve, and how the brand is pronounced when
   spoken (a phonetic respelling for narration/TTS if the written
   form would be misread, e.g. a stylised spelling said as plain
   words). Display always uses the written brand; narration scripts
   use the pronunciation form.
2. **Topic** — the subject of the bulletin, chosen by the user, and
   the explicit search angles that must be covered every day (named
   by the user, broadened until covered). Nothing about the topic is
   preset: the user might answer, for example, "Cybersecurity with
   MITRE" — that is their choice to make; record exactly what they
   answer, angles included.
3. **Schedule** — timezone, and the daily window-close time the
   24-hour research window is anchored on (e.g. 08:00). The window
   runs from that time yesterday to that time today.
4. **Language** — narration/caption language and spelling convention.
5. **Look** — background colour, accent colour, text colours; font
   family/weights if they have a preference. Sample-first rule: show
   a still mockup of the title page and one story card for approval
   before the first full build, and before any later design/audio
   change.
6. **Voice** — TTS provider and voice ID, speed, and an optional
   fallback voice. If the fallback is ever used, report the
   substitution to the user that day.
7. **Per-story analysis framework** — one of:
   - `risk-impact`: RISK and IMPACT chips per story, framed around
     the topic itself;
   - `swot`: STRENGTH / WEAKNESS / OPPORTUNITY / THREAT chips,
     assessed at the macro level for the industry, considering
     company-reported information (earnings, filings, announcements,
     strategy) alongside news reporting;
   - `none`: no analysis chips.
   Chip text must be supported by the story's reporting — never
   invented.
8. **Reference framework — dynamic suggestion step.** There is NO
   preset framework list. After the user enters their topic (item
   2), infer which reference frameworks are commonly used for THAT
   topic and offer them as suggestions for the user to confirm, add
   to, or decline entirely. Example of the mechanism: a user who
   enters the topic "cybersecurity" would be offered options such as
   MITRE ATT&CK and the Cyber Kill Chain; a user who enters a
   different topic gets that topic's own relevant options, inferred
   the same way. Only frameworks the user confirms (or names
   themselves) are saved to config — name plus the framework
   publisher's authority URL — and framework lines on cards are
   verified per the `verify-framework-codes` skill; on/off per
   framework. Never assume a framework the user did not confirm.
9. **Home location label** — the place whose stories get their own
   kicker label (e.g. a country/city name in caps); everything else
   is `GLOBAL`. Also gates the matching location hashtag.
10. **Hashtags** — standing hashtags for every post; story-specific
    ones are added per edition. Tags = hashtag words without `#`.
11. **Disclaimer wording** — on-screen line (every card), spoken line
    (start and end), caption line, all set by the user. Frame it as
    research-based, not as invalidating the content because of how
    it was produced: highlight that it is researched from valid,
    cited sources. Default:
    on-screen `RESEARCHED FROM CITED SOURCES — PLEASE VERIFY THE INFORMATION`;
    spoken "This video is researched from cited sources — please
    verify the information presented before acting on it.";
    caption `Researched from cited sources — please verify the
    information presented before acting.`
    The user may add a production-method note of their own choosing.
12. **Sting** — path to a royalty-free news sting the user is
    licensed to use, plus its attribution line for the description;
    or none. Never use a copyrighted broadcast theme; never ship a
    synthesised chime as a "sting" if the user asked for a real one.
13. **Output directory** and file slug.
14. **Outro call to action** wording (default: "Remember to like,
    comment, and subscribe — it helps make this channel better.").

After the interview: write `config.yaml`, generate the series format
spec from `templates/format-spec.template.md`, render sample stills,
and get approval before the first full build. On later runs, read the
config and spec and proceed. If the user asks to change setup, update
the config and spec, and re-sample if the change is visual/audio.

## Daily run

### Research

- Window: previous day at the configured window-close time → today at
  window-close, in the configured timezone. Inclusive of the opening
  instant, exclusive of the closing instant — a story first published
  exactly at close belongs to tomorrow's edition.
- Sources: major news outlets of each country in the world, plus
  industry-leading news sites for the topic. Cover the configured
  search angles explicitly; if the initial search does not surface
  them, broaden queries and outlets until they are covered.
- Every story needs a **verified first-published time inside the
  window** (original publication time, not a later update). Drop and
  replace any story whose time cannot be verified in-window;
  re-sourcing to another outlet with a verifiable in-window
  first-published time is acceptable. The window is strict: a story
  first published before the window opens is dropped even if the
  previous edition missed it.
- **Follow-up rule:** a story from the previous day returns ONLY as a
  follow-up, and only when there is worthy updated information:
  report only the new update, not the whole story again, and label it
  clearly (FOLLOW-UP in the card kicker, `(follow-up)` in the caption
  story list, follow-up cue opening the narration). The window test
  applies to the update's first-published time. Nothing new → drop
  the story entirely. "Worthy" is the agent's judgement; no fixed
  definition.
- **Multi-source stories:** one story may draw on multiple sources
  when extra sources add value (detail, corroboration, different
  angle). The card shows the primary source (the one establishing the
  first-published time and core facts); the caption lists all sources
  used; the package records each source and what it added. Never name
  a source you did not read; if the primary is paywalled/unavailable,
  use the wire/aggregator that first carried it and name that.
- Rank most important first. Story count is duration-driven: enough
  stories to fill up to 10 minutes, minimum 5 as a hard floor on
  quiet days — verify harder rather than padding with stale stories.
- Record the research cutoff time in the package. If a later
  freshness re-check is part of the user's routine, stories first
  published after the cutoff but before window-close are the
  candidates for a rebuild; genuinely new stories added then carry a
  JUST IN marker (kicker, caption `(just in)`, narration "Just in:
  …"). A card never carries both FOLLOW-UP and JUST IN.

### Bulletin structure

- **Headlines segment first:** the top 3 stories, one short punchy
  hook line each (a teaser, not a fuller intro). Then the body covers
  **all stories in full, including the top 3 again**. Nothing is
  intro-only.
- **Title page:** brand lockup, "HEADLINES", the top 3 short headers
  (2–4 words, title case; shortest faithful version, max 5 words, if
  it cannot be shortened without losing meaning), each with its hook
  underneath (muted 40pt, indented), "and N more stories" when there
  are more than three, the timestamp
  `DD MMM YYYY • HH:MM <TZ> (window closes HH:MM <TZ>)`, and the
  disclaimer.
  - **Displayed hook:** a shortened version, complete sentence,
    fitting ≤2 lines at 40pt. Never truncate mid-sentence — shorten
    further until it fits. Title-page content ends ≤ H−150.
  - **Narrated hook:** may be longer than the displayed version if
    needed; they are not required to be identical. The displayed
    hook is a faithful shortened form — same story and angle, no new
    claims.
- **Spoken intro opens with the date** (e.g. "<Topic>, Monday the 7th
  of December 2026."), then the spoken disclaimer, then "Here are
  today's headlines." and the three hooks. Do not open with a
  headline.
- **Story openings use a location intro, not numbers:** "In <place>
  news", varying to "Also in <place>" when the same place follows
  itself. The same-place test uses the previous story's location even
  when it opened with a follow-up cue. Follow-ups open with "An
  update on [story]: …" or "Returning to [story]: …".
- **1.5-second silence between every section** (intro→story 1,
  between stories, final story→outro), outgoing card held through
  the pause.
- **Outro:** closing cue first — after the final story and the pause,
  the outro section (script sections separated by `---`, no extra
  section) begins exactly "And that was the last story for [Weekday],
  [D Month YYYY]." using the edition date in the configured timezone.
  This replaces any "That is today's <topic> news." lead-in (never say
  both). Then "Sources are in the caption.", the call to action, and
  the spoken disclaimer. Full videos only, not reels/shorts. On screen: LIKE • COMMENT • SUBSCRIBE (or the user's
  CTA words), brand, date, disclaimer. Synthesise the outro fresh
  every build — never reuse a stored outro clip; verification
  correlates against that day's fresh clip.

### Narration

- Professional newscaster style: polished, authoritative, key points
  only. Never read the cards word for word; not conversational.
- If the brand is ever spoken, write it in the narration script in
  its configured pronunciation form (`brand.pronunciation`), not
  necessarily its display spelling, so TTS says it as the owner
  intends.
- Never speak analysis labels ("Risk", "Impact", "Strength", …) as
  labels, and no repeated "The risk is… / The impact is…" formula —
  convey the substance in flowing sentences. Chips stay on screen.
- Per-section clips; each card held for its clip's exact measured
  duration plus the 1.5s pause. Never estimate timings from word
  count.
- Reject any TTS clip whose reported voice ID differs from the
  requested voice (some providers silently substitute) — a mismatch
  is a failed attempt, never silently accepted. Fallback voice only
  for affected sections, reported to the user the same day.
- Script file separates spoken sections with explicit `---` lines;
  the loader splits on `---` (blank-line fallback for old files) with
  a section-count assert as backstop.

### Cards

- Story card per story; no presenter, no footage. Brand mark on
  every card; disclaimer on every card.
- **Background image:** one generated image per story as a
  dimmed/blurred **full-card background** (centre-crop 9:16, series-colour
  gradient overlay stronger top/bottom, slow zoom ~1.00→1.08 under a
  static text overlay). No banner/fixed image box, no icon badges —
  they clutter. Image prompt bans text, logos and recognisable people;
  no copyrighted material. Generate during research/TTS where possible.
  Fallback: plain/icon-only card in the base colour if generation fails
  or the image contains text/logos/people — record per story in the
  package, never block the build for an image.
- **Source bar + claim chip:** prominent slim translucent bar under the
  header, `SOURCE  <primary source>  •  <D MMM HH:MM TZ>`, with a claim
  chip at its right end: CONFIRMED (primary/official or directly
  verified), REPORTED (company statement / single-source, not
  independently confirmed), FOLLOW-UP (follow-up story). Shrink source
  font until bar text and chip fit with no overlap; assert in renderer.
  Analysis boxes translucent over the background; text legible.
- Kicker: `STORY N • <LOCATION>` plus `• FOLLOW-UP` or `• JUST IN`
  where applicable; home-location stories use the configured home
  label, others `GLOBAL`.
- Header in title case: capitalise each word except articles
  (a/an/the), short prepositions (to/of/in/on/at/for) and
  conjunctions (and/or/but); longer prepositions (over/with) are
  capitalised; verbs always capitalised (Be/Is/Are…); both parts of
  hyphenated words capitalised; acronyms keep their usual capitals;
  brand/division names keep their configured capitalisation. Caption
  story-list lines match card headers exactly.
- Source name (publication, not URL) and first-published time
  (`D MMM • HH:MM <TZ>`) on every story card, in the source bar above.
- Analysis chips per configured framework, each point supported by
  the reporting. Framework lines (from the user's chosen framework,
  per config) only when verified — see `verify-framework-codes`;
  omit each line independently when unverified, and never write
  "unmapped" or "not mapped" in any public-facing copy.
- Overflow: re-check every card with the renderer; trim body/chip
  text or shorten the header. Never silently drop a card body, and
  never let text clip under the disclaimer strip — assert content
  bottom ≤ H−150 on every card, counting real wrapped heights
  (including footers).

### Audio and encode

- Sting (if configured): real licensed recording, mixed low under the
  intro/headlines opening only, fading out as the body begins, never
  fighting the voice. Attribution line goes in the description/
  caption package. Note the asset used in the package.
- Encode 1080×1920, 10 fps, libx264 preset veryfast, H.264 + AAC.
  Cards are static, so 10 fps is visually identical to 30 and
  encodes far faster. Trim keyframe-accurately with `-c copy` where
  trimming is needed.

### Package output

Deliver, in the configured output directory:

- `<slug>-briefing-YYYY-MM-DD.mp4`
- `<slug>-script-YYYY-MM-DD.txt`
- `<slug>-package-YYYY-MM-DD.md` recording: research cutoff; story
  list with verified first-published times; each source and what it
  added; exact title, caption (≤5,000 characters, counted and
  recorded), hashtags, tags; sting asset and
  attribution; framework audit (internal only) if frameworks are on;
  verification results.

Title template: `<Series> News D MMM YYYY: <lead short title>,
<second short title>, <third short title>` — title case, ≤100
characters. Caption opens with a hook line drawn from the Headlines
hooks, then the numbered story list (title-case headers, follow-up /
just-in markers), disclaimer line, sources, sting attribution,
hashtags. Hashtag gates are independent: location hashtag only with
a home-location story; framework hashtags (the ones the user
configured for their chosen framework) only with a verified mapping
in that framework.

Present the finished video file itself to the user with the exact
title, caption and hashtags. Stop there — no uploading, scheduling or
publishing steps.

- **Chapters:** description carries a chapters block from measured
  section durations (never estimated): `0:00 Headlines`, one
  `M:SS <short header>` per story, `M:SS Outro`; after sources, before
  hashtags; exact block recorded in the package.
- **Thumbnail:** 1280×720, vague lead hook (no exact figure spoiling
  the lead story), brand + date, reusing the lead story image where
  possible; delivered in the package for the user's initial/unlisted
  upload stage. Short-form reel cuts: no chapters, no thumbnail.

### Verification gate (before delivery)

Verification is a gate, not advisory: if any check fails, fix and
re-verify; do not deliver until all pass.

- ffprobe: duration ≤10 minutes, resolution 1080×1920.
- User-review gate: watch through the rendered video as a viewer via
  frames extracted at 1fps across EVERY section (title page, each
  story, outro — contact sheets per section, actually inspected;
  one mid-section frame is not enough — it misses reveal-order
  glitches). Points/hooks must reveal in displayed order with no
  gap-then-fill, overlap, clipping, flicker, background-image
  legibility/contrast, source-bar/chip overlap, or blank card held too
  long; text legible; title/caption read as a viewer. Any reveal
  timed to a narration phrase must assert the phrase exists in the
  narration text (never silently fall back to mid-section timing),
  and reveal times must assert sorted order. Record the gate result
  in the package.
- Pause gaps: middle 1.0s of each 1.5s gap at or below −50 dBFS.
- Sting: residual above −40 dBFS in the intro window, at or below
  −40 dBFS in body windows, sting-window correlation ≥0.9.
- Closing cue + outro CTA actually spoken (script outro begins with
  exact last-story cue, edition date, no duplicated lead-in;
  user-review gate checks cue after final story before CTA):
  waveform correlation of the final mix's
  outro segment against that day's freshly synthesised outro clip
  (threshold 0.9, with a small lag search — concat/mix can shift a
  few samples; never lag-0 only) plus speech presence. If no
  transcription tool is available, say so honestly — never claim a
  transcription that was not done.
- Source bar + claim chip + first-published time on every story card,
  no overlap; background legible at every zoom frame, no
  text/logos/people in image or recorded fallback; chapters match
  measured durations; thumbnail vague-hook 1280×720; analysis
  chips present and supported; disclaimer on every card.
- Title-page hooks: displayed hook a complete sentence ≤2 lines, no
  mid-sentence truncation; content ends ≤ H−150.
- Headers title case; follow-ups/just-ins labelled in kicker,
  caption and narration; title ≤100 characters; caption opens with a
  hook line; no "unmapped" in public copy.
- Framework audit present in the package (internal only) when
  frameworks are enabled; no unconfirmed mapping shown as settled.

Thresholds and measurement helpers: `scripts/video_common.py`.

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
  used as-is and hash/compared against the approved sample
  (checklist item 4).
- **Overlap assert**: `assert_no_overlap(boxes, padding=8,
  canvas=(W,H))` over every badge/chip/card/source-bar box before
  rendering.
- User-review gate addition: counter near-zero at phrase start and
  landed+pulsing at phrase end; lockup matches the approved sample.

## Figure rules — estimates, dated and unsourced figures

- **Pulse PEAK == phrase end:** for every counter, the pulse must
  PEAK exactly at phrase end, when the counter lands; an envelope
  that merely starts at land peaks late and is a FAIL (record the
  pulse-peak timestamp vs the phrase-end timestamp in the package —
  see `Counter.gate_evidence()`).
- **Estimates carry "~" + currency:** a figure that is an estimate
  per its source MUST display "~" immediately before it everywhere
  it is shown, and money estimates MUST carry their currency.
  Exact figures carry no "~".
- **Dated figures carry "reported as of [date]" in caption AND
  narration:** any figure tied to a reporting date must carry that
  wording next to it in both places (spoken form: full month name).
- **Unsourced figures are excluded:** a figure with no identified
  source in the package's research record must not be shown or
  narrated; it may be used only once a source for it is cited.
  Register every figure and run `check_figures(figures,
  caption_text, vo_text)` before rendering; any violation stops
  the build.

## Mandatory viewer-evidence checklist

The 1fps contact sheet is necessary but not sufficient: it cannot see
sub-second audio sync, pulse landing, or flicker between frames, and a
bare "gate passed" note proves nothing. Every item is pass/fail with
evidence recorded in the package (item | PASS/FAIL/N-A+reason |
timestamps, frame files, measured values, hashes). No evidence =
FAIL. Any FAIL = do not deliver/upload/publish until fixed,
re-rendered and re-gated in full.

1. Audio-sync source: sentence-level measured TTS only (interpolation
   inside the containing sentence); whole-section character-position
   timing estimates banned (grep build script, zero hits);
   phrase-exists and sorted-reveal asserts recorded, no silent
   mid-section fallback.
2. Counter sync: `assert_sync()` per counter; package lists target,
   phrase, phrase start/end, fraction at phrase start (<10%) and at
   phrase end (landed, ~100%, pulse PEAK == phrase end — an envelope
   that merely starts at land peaks late and is a FAIL); frames at
   phrase start and end inspected. Never count from card appearance;
   no front-loaded ease-out.
3. Reveal instants: frames at every reveal instant (±0.1s) plus
   phrase start/end — absent before, present after, narration order,
   no gap-then-fill — on top of 1fps contact sheets per section.
4. Lockup: approved file/hash compare, never redraw. Render only via
   the shared helper from config-pinned approved parameters; record
   helper hash; verify the approved sample file's sha256 before
   building; compare rendered title/outro/mini lockup crops against
   the approved sample per placement and record the result.
5. Overlap/clipping: `assert_no_overlap(boxes, padding=8,
   canvas=(W,H))` over every badge/chip/card/source-bar/header/
   footer/disclaimer box on every card/slide before rendering;
   content-bottom and text-fit asserted, never silently dropped;
   densest-card frames inspected.
6. Source/disclaimer legibility at full resolution and phone-size
   downscale, over any background imagery at zoom start/middle/end;
   background contains no text/logos/people or fallback recorded.
7. Reveal order, blank holds and flicker checked across 1fps and
   reveal-instant frames; hooks complete, no mid-sentence truncation.
8. Thumbnail/title/description/caption read exactly as published, as
   a viewer: title length/case, vague hook (no spoiled figure),
   thumbnail legible at small size or failure recorded, caption
   structure, sources, chapters matching measured durations,
   hashtags, music attribution. Short-form cuts gated separately.
9. Sting/outro/pauses measured: sting intro-only, pause gaps silent,
   closing cue exact, call to action and spoken disclaimer verified
   (waveform correlation vs the fresh outro clip; never claim a
   transcription that was not done).
10. Brand pronunciation: spoken form from config used in narration
    scripts, display form on screen; grep recorded.
11. Package evidence table + verdict mandatory. Missing evidence or
    any FAIL stops delivery/upload/publish; publishing steps proceed
    only on a recorded PASS, and rebuilds are re-gated in full.
