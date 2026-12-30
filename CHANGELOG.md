# Changelog

## 2.2.1 (30 December 2026)

- In Claude Code, your own permission settings now decide when the two skills may read files and open web pages. You may see more questions.

No rating, tier or rule changed.

## 2.2.0 (30 December 2026)

Fixes from a trial of the first steps. **No rating or tier changed.** One Level 2 routing rule did; see below.

- The first steps come in one order everywhere: name who decides, list the tools, check the terms, then score. "Do this today" now says what "trains on it" means, and to have a person or voicemail ready before switching off a tool that answers the phone.
- The README says Handrail covers AI only and where to start for the rest. Its download link goes to the latest release, not to work in progress.
- `kit/word/roles-and-profile.docx`: the Level 2 roles and profile as one Word form, with a filled example for a 140-person manufacturer that has no security chief and no committee.
- The inventory spreadsheets no longer send Level 1 users to the Level 2 rubric, and the policy names the right page for regulated data.
- The README sends a growing company to Level 1 first, then Level 2.
- Export-controlled data is named wherever regulated data is listed for scoring, as the model's own definition already did. No rating changed.
- The charter says how it works when one person decides instead of a committee.
- "CISO" and "export-controlled data" are explained.
- The first steps say they suit any size, what to send today, and when a notetaker is an agent.

**Routing changed at Level 2.** A High use may be decided by a committee, as before, or by one named senior person who neither asked for the tool nor accepts its risk, with a written security review. A backup decides when that person has a conflict or is away. HR or legal also reviews when people could be affected. The Severe and designed-path rows follow whoever decides High. An outside IT firm may review but not decide. If you have a committee, nothing changes in who decides.

## 2.1.0 (27 December 2026)

Easier to start for a small business, and easier to connect for a mid-size organization. **No rating, tier or rule changed.** A list you have already filled in keeps every tier it had.

For a small business:

- A "Do this today" box opens the README and Level 1: five lines, including which Severe use to deal with first.
- The policy, incident card and staff briefing are Word files in `kit/word/`, with the gaps to fill in yellow. They are made from the Markdown by `tools/make-word`, and GitHub fails the check if they fall out of step.
- Tools people already use, and nobody has decided on, get 30 days, as they already did at Level 2. Client or regulated data in personal accounts or in plans that train on it stops at once, and so does anything that acts by itself. This is in Level 1 and the policy template.
- `kit/vendor-email.md`: a ready email that asks a vendor the five questions.
- A second Level 1 example: an invented four-person property management office.

For a mid-size organization:

- `kit/board-report.md`: a one-page quarterly report, filled from the AI register.
- `kit/questionnaire-answers.md`: answers to customers' AI questions to write once and reuse, each with the document behind it.
- `docs/where-handrail-plugs-in.md`: how Handrail connects to a risk list, a vendor process and an incident plan, and the least to have if there are none.

Corrected:

- **OWASP numbers now follow the 2026 list for LLM applications.** Eight of the ten numbers changed, and "System Prompt Leakage" became the wider "Hidden Context Exposure". Updated in the crosswalk data, page and spreadsheet, the plugin copy and three example records. If you copied LLM numbers into your own records, check them against the new list.
- `docs/laws-and-dates.md`: a short table of AI laws with their dates, official links and the day each was checked. The EU AI Act was amended in July 2026: its main duties for high-risk uses now start on 2 December 2027 and 2 August 2028. The crosswalk now cites Article 4a where it cited Article 10(5), which was deleted, and describes the new wording of Article 4.
- The inventory spreadsheets have a Reminder column. It asks you to name the setting that breaks the trifecta, or the part that is missing, and never changes the tier. The instructions now say what to pick when the trifecta check does not apply: "No".
- More tests for the inventory rules. One old test passed even without the rule it was meant to test; it now fails when that rule is removed.

## 2.0.0 (released 27 December 2026)

First public release of Handrail, built on the Three Surfaces model.

- The model: three surfaces (Data, People, Capability), 14 rated questions, worst rating wins, the lethal-trifecta rule, ceilings and routing by program level (`data/model.yaml`, model version 0.6.0).
- Function and control catalog derived from the AI Security Risk Workbook v3.0 by Jason Robbins, with his identifiers (`data/functions.yaml`, `data/controls.yaml`).
- Framework crosswalks: ISO/IEC 42001, NIST AI RMF and AI 600-1, MITRE ATLAS, OWASP, EU AI Act, CSA AI Controls Matrix (IDs only), SOC 2 (IDs only).
- Level 1 and Level 2 templates, guides and walkthroughs.
- Worked examples: a five-person consulting practice (Level 1) and a SaaS company (Level 2).
- Optional Claude skill plugin: `handrail-assessor` and `handrail-advisor`.
- `tools/check` for the data, templates and example records.

### Fixed 27 December 2026

- **The inventory spreadsheets could show a tool as safer than it is.** A row with unanswered questions got a tier from the answers it had, so one Low and ten blanks showed Low and not provisional. A misspelled rating was accepted and ignored. A row now shows "Incomplete" or "Check ratings" unless one answer already makes it Severe, and is provisional while an answer is missing. This affected `kit/inventory.xlsx`, `kit/ai-register.xlsx` and the consulting example. **If you filled in an earlier copy, look again at any row with blank ratings.** The consulting example's own tiers were right and have not changed.
- Follow-up questions take "Not needed", so a blank always means nobody has answered.
- "Applies (u)" is a choice for a trifecta nobody can rule out, and any "(u)" on the trifecta rates Severe. Before, typing it could lower the tier.
- Every drop-down list in the inventory and the AI register refuses values that are not on it.
- `tools/check` applies the same rule to CSV inventories and checks the spreadsheets, and `tools/test_spreadsheet.py` calculates them on GitHub.
- The README says how to download the kit, Level 1 gives one time for writing the policy, and the assessment record names the current model version.

Level 3 (an ISO/IEC 42001 management system) is planned.

## Model history

- **0.7.0** (2026-12-28). The words for a Severe sensitivity rating name export-controlled data, which the definition of Restricted already covered. Any change to who decides is listed under release 2.2.0.

- **0.6.0** (2026-10-22). Designed path for regulated data: an organization that declares a program for a kind of regulated data can approve a use case whose only Severe rating is that data, with fixed treatments in place, without an exception. The tier stays Severe.

- **0.5.0** (2026-10-22). Trifecta rated as configured, with the settings that break each leg; a broken leg needs evidence or a named control; the unknown rule covers untrusted input, external reach and the exfiltration path; pasted documents and marketing pages cannot lower a rating or fill an unknown; "own tenant" defined; Level 1 follow-up ratings count toward the tier; vendor controls apply to internal builds on a third-party model; rules for chat that answers outside users; program triggers, required-control rule, organization profile and decision values written into the model.
- **0.4.0** (2026-10-22). Level 2 runs on the derived function and control catalog.
- **0.3.0** (2026-10-22). Disclosure moved to People; audience counts who sees output before review; decision impact covers harm to clients; trifecta exfiltration leg narrowed; vendor contract terms count as reviewed evidence; decision targets added.
- **0.2.0** (2026-10-21). Personal data under contract rated Confidential (High); Severe kept for regulated data. Source code classified per repository.

## Open questions on the model

- Should two surfaces both rated High escalate to Severe? The model says no and keeps worst-rating-wins only.
- Function ladder rung ratings, especially Influence at Medium.
- Where the Medium and High audience boundary sits for a large organization's internal-only use.
- Should a large volume of ordinary personal data (for example over 10,000 people) move data sensitivity up one level?
- Should the model separate inherent from residual risk throughout, not only for regulated data on the designed path?

<!-- licence-footer -->

---

*Handrail by [Keith Crawford](https://keithcrawford.me). Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). If you adapt this page, keep this line and say what you changed.*
