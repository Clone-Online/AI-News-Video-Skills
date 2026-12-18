# Sync map — live pipeline ↔ this repo

This repo is the generic, public version of a live news-video
pipeline. When the live pipeline's format rules change, the change is
ported here in generalised form (brand/topic specifics replaced by
config keys), committed, and pushed. This file is the map for whoever
does that porting. The live pipeline's topics are whatever its owner
configured; nothing about any topic or framework is preset here —
topic and framework are user-chosen config in these skills.

## Mapping

| Live source (private) | Repo file | Porting notes |
|---|---|---|
| Series format spec #1 (daily bulletin) | `skills/daily-news-video/SKILL.md` + `templates/format-spec.template.md` | Bulletin structure, window/follow-up rules, hooks, cards, narration, encode, verification. Per-story analysis style becomes the `analysis.framework` config option. |
| Series format spec #2 (daily bulletin, second series) | same two files | Macro-level SWOT becomes the `swot` config option; second brand/colour scheme becomes config values. |
| Framework-code verification custom skill | `skills/verify-framework-codes/SKILL.md` | Generalised to whichever framework the user confirmed at setup; live-only reporting/escalation lines removed. |
| Shared build helpers (`video_common.py`) | `scripts/video_common.py` | Thresholds and measurement helpers kept; brand/topic constants and provider-specific TTS code removed, replaced by config notes. |
| Per-day build scripts (card rendering, TTS, mix, encode) | `scripts/README.md` | Documented as a reference-implementation outline, not copied — live scripts embed brand specifics. |
| Case-studies series standard, ranked backlog, produce-ahead queue + daily release rule | companion case-study repo, `skills/case-studies/SKILL.md` | Academic structure, per-slide citation/claim chips, vague-hook/counter rules, queue statuses and strict-order release generalised; subject area and framework are user-chosen config; platform/account/playlist specifics become config. |
| Brand lockup, colours, voice, hashtags, sting asset, schedule | `templates/config.example.yaml` | Become first-run interview questions + config keys with neutral placeholders. |

## Always excluded from this repo

- **All uploading/publishing specifics**: platform studio workflows,
  schedulers, visibility flips, collection management, duplicate
  handling, sign-in details. The daily-news skill ends at a verified
  file + package; the case-studies skill describes an optional,
  user-configured queue/release workflow only in generic terms.
- Brand names, channel names, account names/emails, personal names,
  private file paths, chat/delivery details.
- Any baked-in topic or framework: topics and frameworks enter only
  as user answers in the setup interview (frameworks via the dynamic
  suggestion step: infer options from the user's topic, user
  confirms/adds/declines).
- Copyrighted or licensed assets (sting audio, fonts, images) —
  document how users add their own licensed equivalents.
- Dated packages, logs, verification frames, generated media.
- Decision history/dates tied to the live channel — port the rule,
  not the anecdote (a neutral worked example is fine).

## Porting checklist for a live change

1. Identify which repo file(s) the live change maps to (table above).
2. Rewrite with placeholders/config keys; check no excluded content
   (list above) sneaks in.
3. If the change adds a user choice, add the interview question to
   the skill, the key to `config.example.yaml`, and the placeholder
   to the format-spec template.
4. Grep the repo for brand/personal/platform-workflow terms — must be
   zero hits before committing.
5. Commit with a message naming the rule changed, not the live
   channel's internal history.
