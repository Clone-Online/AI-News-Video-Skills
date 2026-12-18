# Verify framework codes

Optional companion to the `daily-news-video` and `case-studies`
skills. Use it **only for the reference framework the user confirmed
in setup** — there is no preset framework. Setup works like this:
the user enters their topic, the agent infers frameworks commonly
used for that topic and suggests them, and the user confirms, adds
to, or declines them. (Example of the mechanism: a user who chooses
"Cybersecurity with MITRE" has confirmed MITRE ATT&CK as their
framework; another topic brings its own framework.) The confirmed
framework's name and its publisher's authority URL live in config
(`frameworks[].name`, `frameworks[].authority_url`). If no framework
was confirmed, or the series uses a chip-only analysis framework
(e.g. SWOT), do not use this skill and keep all framework-code
references out of cards, narration and caption.

## Verify each code before you assign it

- Assign a code from the user's framework only when the source
  reporting describes behaviour/facts that match that code's entry
  in the framework.
- Open the framework publisher's page for each candidate code (via
  the authority URL in config) and check the code, its name and its
  category against the behaviour in the reporting before using it.
  Check the right edition/matrix of the framework where it has more
  than one.
- Require the reporting to describe the same behaviour as the code's
  description and examples, not just the same topic or tool. A
  framework page alone is not proof.
- If the authority site cannot be reached, mark the mapping
  unconfirmed (source unreachable) in the internal audit and do not
  show it on the card.
- Never infer a code from a product name, organisation name, person
  name or the general topic of a story.
- Vendor/primary reporting that describes the incident behaviour in
  detail may be used as evidence after you check the behaviour
  match. A summary that only names a code without describing
  incident behaviour is a lead, not proof.
- Map a phase/stage code (where the chosen framework has phases)
  only when the reporting establishes that phase for the incident
  described, using the framework publisher's phase names exactly.
  Record in the audit the passage that establishes the phase and
  check the behaviour matches that phase's meaning. A phase named in
  passing with no behaviour described is unconfirmed, not assigned.
  Expect most news stories to have no phase line — reporting rarely
  establishes phases. Never invent a phase to fill a sequence.
- Omit a mapping when reporting is thin; a clear source link beats a
  precise-looking code that is wrong.
- Re-verify mappings for follow-up stories against the update
  reporting; do not carry a mapping forward unless the update
  describes the same behaviour.

## Outcomes

- **ASSIGNED**: reporting describes behaviour matching the code and
  the code/name/category check passed on the framework authority
  site; or, for a phase, reporting establishes the phase.
- **UNCONFIRMED**: reporting suggests a code/phase but the behaviour
  match is partial, or the source check could not be completed.
  Internal audit only — never on a card, in narration or in the
  caption; never show an unconfirmed mapping as settled.
- **NOT MAPPED**: no reporting describes matching behaviour; omit the
  line entirely.

Worked example of restraint: a research summary describing a code in
general (not behaviour in a confirmed incident) does not assign that
code — record it unconfirmed with the reason. Verify codes against
the framework authority site before reusing any example; do not copy
codes blindly.

## Presentation

- Omit each line independently: keep a verified code line when there
  is no phase line, and vice versa.
- Card line format: just the value, no label prefix (the box header
  already names the framework) — e.g. `<code> — <entry name>
  (Category: <category>)` and `<phase name>`.
- Never write "unmapped" or "not mapped" in any public-facing copy
  (card, narration, caption). The word is allowed only in the
  package file's internal audit.
- Hashtags: a framework hashtag (the one the user configured for
  their framework) only when at least one story has an ASSIGNED
  mapping in that framework. Check the audit before finalising the
  caption; never include the tag on an unconfirmed mapping.
- If a wrong mapping ever reaches a published video, record the
  correction in that day's package audit and tell the user; fix it in
  the next edition or as the user directs — do not silently re-edit
  published work.

## Audit record (package file, internal only)

Every package carries a framework audit section marked internal
only. One line per story: story number, title, code outcome, phase
outcome, source URL, checked date. Include candidates considered but
not assigned, with the reason, and the per-story checklist (candidate
code, page checked, code/name/category match, outcome and reason).
