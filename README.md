# news-video-skills

Agent skills for producing a **daily news-bulletin video** and **long-form cybersecurity case-study videos** — vertical
1080×1920, up to 10 minutes, researched fresh each day from real news
sources, narrated, verified, and packaged with a title, caption and
hashtags ready for you to publish wherever you like.

The skills are generic: on first run they interview you for your brand,
topic, colours, voice and format choices, save the answers to a
`config.yaml`, and read that config on every later run. Nothing about
any specific channel, brand or topic is baked in.

**Scope boundary:** the daily-news skill ends at a verified video file
plus its title/caption/hashtag package, with **no uploading or
publishing steps**. The case-studies skill optionally describes a
produce-ahead queue and one-release-per-day workflow in generic,
user-configured terms only — no platform, account, or scheduler
specifics are baked in.

## What's inside

| Path | What it is |
|---|---|
| `skills/daily-news-video/SKILL.md` | Main skill: first-run setup interview, daily research rules, bulletin structure, narration, cards, encode, verification gate, package output |
| `skills/cybersecurity-case-studies/SKILL.md` | Long-form academic case studies from a ranked incident backlog: cited per slide, timeline, verified framework mapping, produce-ahead queue with one scheduled release per day in ranked order |
| `skills/verify-framework-codes/SKILL.md` | Optional skill: verifying MITRE ATT&CK / Cyber Kill Chain mappings for security topics (only used if you enable frameworks in setup) |
| `templates/config.example.yaml` | Every config key with neutral placeholder values |
| `templates/format-spec.template.md` | A per-series format spec your agent fills in from your setup answers and then follows |
| `scripts/video_common.py` | Generic, config-parameterised helpers: verification thresholds, audio measurement, waveform correlation, checklist runner |
| `scripts/README.md` | How the reference implementation fits together; how to add your own licensed sting |

## Install

Copy the skill folders into your agent's skills directory, e.g.:

```sh
cp -r skills/daily-news-video      <your-agent-skills-dir>/
cp -r skills/cybersecurity-case-studies <your-agent-skills-dir>/  # optional, case-study series
cp -r skills/verify-framework-codes <your-agent-skills-dir>/   # optional, security topics
cp -r templates scripts            <your-project-dir>/
```

Then ask your agent to "make today's news video". On the first run it
will interview you (brand name, division/topic label, topic and search
angles, timezone and daily window, language, accent colours, voice,
per-story analysis framework, hashtags, disclaimer wording, output
directory) and save your answers to `config.yaml`. Later runs read the
config and go straight to research. Say "change my setup" any time to
revise an answer.

## What a run produces

In your configured output directory, per edition:

- `<slug>-briefing-YYYY-MM-DD.mp4` — the verified video
  (1080×1920, 10 fps, H.264 + AAC, ≤10 minutes)
- `<slug>-script-YYYY-MM-DD.txt` — the narration script, sections
  separated by `---`
- `<slug>-package-YYYY-MM-DD.md` — research cutoff, story list with
  verified first-published times and sources, exact title, caption,
  hashtags, tags, and the verification results

## Requirements

- An AI agent that can browse/research the web and run shell commands
- `ffmpeg` / `ffprobe`
- Python 3 with Pillow (card rendering)
- A text-to-speech provider your agent can call (any voice; configured
  in setup, with an optional fallback voice)
- Optional: a royalty-free news sting you have a licence for (see
  `scripts/README.md` — no audio assets are included in this repo)

## Format in brief

- **Headlines first:** top 3 stories as short hooks, then every story
  in full (including the top 3 again). Story count fills up to
  10 minutes; minimum 5 on a quiet day.
- **Strict 24-hour window:** every story's *first-published* time is
  verified inside the window; yesterday's stories return only as
  labelled follow-ups with genuinely new information.
- **Cards carry the detail** (headline, analysis chips, source,
  first-published time, disclaimer); narration is newscaster-style key
  points, never reading the cards aloud.
- **Verification is a gate:** duration/resolution, per-section frame
  checks, silent pauses, sting placement, spoken outro — the video is
  not delivered until every check passes.

## Licence

MIT — see [LICENSE](LICENSE). News content, brand assets, voices and
music you use remain subject to their own licences; source every story
and credit licensed audio in your description.
