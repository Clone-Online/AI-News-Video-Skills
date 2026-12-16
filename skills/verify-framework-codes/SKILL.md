# Verify MITRE ATT&CK and Cyber Kill Chain mappings

Optional companion to the `daily-news-video` skill. Use it **only if
the user enabled reference frameworks in their setup** (typically a
cybersecurity topic). If frameworks are off, or the series uses a
different analysis framework (e.g. SWOT), do not use this skill and
keep all MITRE/Kill Chain references out of cards, narration and
caption.

## Verify each code before you assign it

- Assign a MITRE ATT&CK technique ID only when the source reporting
  describes behaviour that matches that technique.
- Open the MITRE ATT&CK page for each candidate ID (e.g.
  `https://attack.mitre.org/techniques/T1485/`; slash form
  `T1059/001/` in URLs, dot form `T1059.001` in text) and check the
  ID, technique name and tactic against the behaviour in the
  reporting before using the ID. Check the right matrix — Enterprise
  by default; note Mobile/ICS where relevant.
- Require the reporting to describe the same behaviour as the
  technique description and its procedure examples, not just the same
  topic or tool. A technique page alone is not proof.
- If attack.mitre.org cannot be reached, mark the mapping unconfirmed
  (source unreachable) in the internal audit and do not show it on
  the card.
- Never infer a technique ID from a malware name, victim name,
  product name or the general topic of a story.
- Vendor primary reporting that describes the incident behaviour in
  detail may be used as evidence after you check the behaviour match.
  A summary that only names a technique without describing incident
  behaviour is a lead, not proof.
- Map a Cyber Kill Chain phase only when the reporting establishes
  that phase for the incident described. Use the Lockheed Martin
  phase names exactly: Reconnaissance, Weaponisation, Delivery,
  Exploitation, Installation, Command and Control, Actions on
  Objectives. Record in the audit the passage that establishes the
  phase and check the behaviour matches that phase's meaning. A phase
  named in passing with no behaviour described is unconfirmed, not
  assigned. Expect most news stories to have no Kill Chain line —
  reporting rarely establishes phases. Never invent a phase to fill
  the chain (e.g. leave Weaponisation blank when not evidenced).
- Omit a mapping when reporting is thin; a clear source link beats a
  precise-looking code that is wrong.
- Re-verify mappings for follow-up stories against the update
  reporting; do not carry a mapping forward unless the update
  describes the same behaviour.

## Outcomes

- **ASSIGNED** (MITRE): reporting describes behaviour matching the
  technique and the ID/name/tactic check passed on attack.mitre.org.
- **ASSIGNED** (Kill Chain): reporting establishes the phase.
- **UNCONFIRMED**: reporting suggests a technique/phase but the
  behaviour match is partial, or the source check could not be
  completed. Internal audit only — never on a card, in narration or
  in the caption; never show an unconfirmed mapping as settled.
- **NOT MAPPED**: no reporting describes matching behaviour; omit the
  line entirely.

Worked example of restraint: a vendor research summary describing a
technique in general (not behaviour in a confirmed incident) does not
assign that technique — record it unconfirmed with the reason.
Verify IDs against attack.mitre.org before reusing any example; do
not copy IDs blindly.

## Presentation

- Omit each line independently: keep a verified MITRE line when there
  is no Kill Chain phase, and vice versa.
- Card line format: just the value, no label prefix (the box header
  already names the framework) — e.g.
  `T1190 — Exploit Public-Facing Application (Tactic: Initial Access)`
  and `Exploitation`.
- Never write "unmapped" or "not mapped" in any public-facing copy
  (card, narration, caption). The word is allowed only in the
  package file's internal audit.
- Hashtags: `#MITRE` only when at least one story has an ASSIGNED
  MITRE mapping; `#KillChain` only when at least one story has an
  ASSIGNED Kill Chain phase. Check the audit before finalising the
  caption; never include either tag on an unconfirmed mapping.
- If a wrong mapping ever reaches a published video, record the
  correction in that day's package audit and tell the user; fix it in
  the next edition or as the user directs — do not silently re-edit
  published work.

## Audit record (package file, internal only)

Every package carries a MITRE ATT&CK / Cyber Kill Chain audit section
marked internal only. One line per story: story number, title, MITRE
outcome, Kill Chain outcome, source URL, checked date. Include
candidates considered but not assigned, with the reason, and the
per-story checklist (candidate ID, page checked, ID/name/tactic
match, outcome and reason).
