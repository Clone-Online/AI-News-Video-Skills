# AI News Video Skills

Generic agent skills for producing daily news videos — bring your own brand, topic, colours and voice. First run asks for your setup and saves it to a config; every run after that follows your saved format.

## Skills

- **daily-news-video** (`skills/daily-news-video/SKILL.md`) — research a strict time window, rank stories, build a bulletin-format video (headlines segment, story cards with source + first-published time, narration, disclaimer), verify it, and package title/caption/hashtags ready to publish.
- **verify-framework-codes** (`skills/verify-framework-codes/SKILL.md`) — verify MITRE ATT&CK technique IDs and Cyber Kill Chain phases against source reporting before they appear on screen. Never infer a code from a name alone.

## Also included

- `templates/` — example config and format-spec template
- `scripts/video_common.py` — de-branded verification helpers (duration/resolution, silent pauses, sting/outro checks)

## Principles

- Researched from cited sources, summarised by AI — verify before acting
- Every story inside the window, first-published times verified
- Follow-ups only with worthy new information, labelled as follow-ups
- Verification is a gate, not a formality

## Related

Case-study videos live in the companion repo: [AI-Case-Study-Video](https://github.com/Clone-Online/AI-Case-Study-Video).

MIT licensed.
