# Reference implementation notes

`video_common.py` holds the parts of the pipeline that are identical
for every brand/topic: verification thresholds, audio measurement
(RMS dBFS, lag-searched waveform correlation), ffprobe wrappers and a
checklist runner. Everything brand- or topic-specific is read from
`config.yaml` by your build script.

A build script for one edition follows this shape:

1. **Load config + format spec.** Brand, colours, topic, window,
   voice, framework, hashtags, output paths.
2. **Research** per the skill's window/follow-up/multi-source rules;
   write the story list with verified first-published times.
3. **Write the script** — intro (date, disclaimer, headlines hooks),
   one section per story (location intro, key points, no spoken
   analysis labels), outro (last-story closing cue with edition date, sources line, CTA, disclaimer; full videos only). Sections
   separated by `---`.
4. **Render cards** with Pillow at 1080×1920: title page, one card per
   story (generated image dimmed/blurred as full-card background + gradient
   overlay + slow zoom, no banner/badges, no text/logos/people;
   source bar + CONFIRMED/REPORTED/FOLLOW-UP chip, no overlap;
   plain-card fallback), outro card. Also render the 1280×720
   vague-hook thumbnail and compute chapters from measured section
   durations for the package. Wrap text with real measured widths;
   assert every card's content bottom ≤ H−150 (count real wrapped
   heights, including footers); trim body text rather than dropping
   it or letting it clip.
5. **Synthesise narration** per section with your TTS provider.
   Check the provider's reported voice ID matches the request — some
   providers silently substitute a different voice; treat a mismatch
   as a failed attempt. Fallback voice only for affected sections,
   reported to the user. Measure each clip's exact duration; never
   estimate from word count.
6. **Mix audio:** pre-decode sting (if any) and narration to matching
   44.1 kHz stereo WAVs, mix the sting low under the intro opening
   only (e.g. `amix=inputs=2:normalize=0`, sting volume ~0.127,
   fading out as the body begins), insert 1.5s silence between
   sections with the outgoing card held through each pause.
7. **Encode:** 1080×1920, 10 fps, libx264 `veryfast`, H.264 + AAC.
   Text overlays are static (slow background zoom only); 10 fps is far
   faster. Trim with `-c copy` (keyframe-accurate) if needed.
8. **Verify** with the skill's checklist using `video_common.py`
   gates: ffprobe duration/resolution; user-review gate (1fps frames
   across every section inspected as a viewer — reveal order, no
   gap-then-fill/overlap/clipping/flicker; reveal-phrase asserts and
   sorted reveal times); pause-gap silence ≤ −50 dBFS; sting residual
   intro vs body and sting-window correlation ≥ 0.9; closing-cue/outro
   correlation ≥ 0.9 against that day's fresh outro clip (lag search,
   never lag-0 only) plus speech presence. Verification is a gate —
   fix and re-verify on any failure.
9. **Write the package** (`.md`): cutoff, stories/times/sources,
   title, caption, hashtags, tags, sting attribution, framework
   audit if enabled, verification results. Deliver video + package
   to the user. Stop — publishing is the user's step.

## Adding your own sting

No audio assets are included in this repo. To use a news sting:

- Pick a **real recorded** royalty-free sting from a sound library
  whose licence permits your use (check the licence on the source
  page; keep a note of it). Avoid copyrighted broadcast themes.
- Put the file path and the exact attribution line the licence
  requires into `config.yaml` (`sting.path`, `sting.attribution`);
  the attribution goes into every description/caption package.
- Mix it low under the headlines opening only and fade it out as the
  body begins; verify placement with the residual/correlation gates.

- `video_common.py` also carries the template guards: phrase-synced
  `Counter` (counts only while the number is spoken, lands at phrase
  end, pulse PEAK == phrase end; `gate_evidence()` records the peak
  timestamp), the figure-rule helpers (`assert_estimate_display`,
  `check_figures` — estimates carry "~" + currency, dated figures
  carry "reported as of [date]" in caption and narration),
  sentence-level measured-TTS `SentenceTiming` reveals
  (no whole-section character estimates), `assert_no_overlap` for
  badge/chip/card boxes, and approved `draw_lockup` rendering from
  the config-pinned parameters captured from the user's approved
  sample (never redraw or re-derive the logo per build).
