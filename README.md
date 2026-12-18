# News Video Skills

Generic agent skills for producing daily news videos — bring your own brand, topic, colours and voice. Nothing about any topic is baked in: on first run the skill asks you to choose your topic and any reference framework you want (for example, you might choose "Cybersecurity with MITRE" — that is your choice to make, never a preset), saves the answers to a config, and every run after that follows your saved format.

## Skills

- **daily-news-video** (`skills/daily-news-video/SKILL.md`) — research a strict time window, rank stories, build a bulletin-format video (headlines segment, story cards with source + first-published time, narration, disclaimer), verify it, and package title/caption/hashtags ready to publish.
- **verify-framework-codes** (`skills/verify-framework-codes/SKILL.md`) — verify codes from your chosen reference framework (the one you named in setup, e.g. MITRE ATT&CK if that is the framework you picked) against source reporting before they appear on screen. Never infer a code from a name alone.

## Also included

- `templates/` — example config and format-spec template
- `scripts/video_common.py` — de-branded verification helpers (duration/resolution, silent pauses, sting/outro checks)

## Principles

- Researched from cited sources — verify before acting
- Every story inside the window, first-published times verified
- Follow-ups only with worthy new information, labelled as follow-ups
- Verification is a gate, not a formality

## Related

Case-study videos live in the companion case-study repo (see the link in the case-studies skill).

MIT licensed.
