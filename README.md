<img src="brand/icon.svg" width="96" height="96" alt="Handrail logo: white stairs with an amber handrail on a teal square">

# Handrail

**Guardrails stop you. A handrail helps you climb.**

Handrail is an open kit for deciding which AI tools your organization can use, on what terms, and who decides. A five-person firm starts with a one-page policy and an afternoon of work; a software company climbs to named owners, assessment records and, when it is ready, an ISO/IEC 42001 program. The steps are the same; what changes is how much you write down.

At its core is the **Three Surfaces** model. Every use of AI touches three surfaces: the **data** it handles, the **people** who see and rely on what it produces, and the **capability** it has to act on its own. Rate each Low, Medium, High or Severe. The worst rating decides.

Handrail covers AI only. If you were asked to sort out governance or risk in general, start with [Where Handrail plugs in](docs/where-handrail-plugs-in.md): it lists the least to have for the rest.

## Do this today

For an organization of any size with no AI rules yet.

<!-- today -->
1. **Name one person who decides which AI tools are allowed. Then write down every AI tool anyone uses for work.** Include personal accounts, and AI features inside software you already pay for.
2. **Stop this first:** client or regulated information (health, payment, government ID, anything about children) going into personal accounts, or into any plan that trains on it (the vendor uses what you type in to improve its AI).
3. **Stop this next:** anything that sends, posts, changes or deletes things by itself. If it answers your phone or messages, have a person or voicemail ready to take over first. Then switch that part off until you have looked at it.
4. **Give every other tool already in use 30 days.** By day 30 each tool has a decision, or its use stops.
5. **Tell everyone today** about lines 2 and 3, and who to ask before using a new tool.
<!-- /today -->

Keep the list in the [inventory spreadsheet](kit/inventory.xlsx); for today, the first five columns are enough. Then set aside an afternoon for [Level 1](docs/level-1.md). It gives you a decided list and a policy. A growing company does the same, then goes on to [Level 2](docs/level-2.md).

## Start here

| If you are | Start with | You end up with |
| --- | --- | --- |
| New to this | [The 101](docs/101.md) | Ten minutes, the whole idea |
| A small team that buys AI tools | [Level 1](docs/level-1.md) | A one-page policy, a rated list of your AI tools, a vendor terms check and an incident card |
| A growing company, or customers are asking | [Level 1](docs/level-1.md) first, then [Level 2](docs/level-2.md) | Named owners, an intake form, an assessment record per tool, a register, a review calendar |
| Asked to sort out governance or risk in general, whether or not you have a risk list, vendor process or incident plan | [Where Handrail plugs in](docs/where-handrail-plugs-in.md) | One connected set, and the least to have if you have none |
| Wondering which AI laws have dates | [Laws and dates](docs/laws-and-dates.md) | A short table with official links and the day each was checked |
| Preparing for an ISO/IEC 42001 audit | [What Level 2 evidences](docs/what-level-2-evidences.md) | An honest map of what Level 2 covers and what Level 3 adds (Level 3 is planned) |
| Mapping AI controls to SOC 2, ISO/IEC 42001, NIST or the EU AI Act | [Master crosswalk](docs/crosswalk.md) ([spreadsheet](kit/crosswalk.xlsx)) | Every control with its framework references; the spreadsheet covers eight frameworks and filters by any of them |

To get the files, open the [latest release](https://github.com/tsudo/handrail/releases/latest), choose "Source code (zip)" under Assets, unzip it and open the `kit` folder. You do not need a GitHub account.

No software is required. The policy, incident card, staff briefing, and Level 2 roles and profile form are [Word files](kit/word/) you can fill in. The inventory and register are spreadsheets with drop-down lists that work out tiers for you. The other templates are plain text (Markdown) files; read them on GitHub and copy what you need. An optional skill plugin for Claude helps you score tools and draft documents.

## What is in the repository

| Folder | Holds |
| --- | --- |
| `docs/` | Everything to read: the 101, the Level 1 and Level 2 walkthroughs, the reasoning behind the model, single-task guides, the master crosswalk, a glossary and references |
| `kit/` | Everything to copy: templates and spreadsheets. Each has sections marked Level 1, Level 2 or Level 3; fill the sections for your level |
| `examples/` | Three fictional organizations, filled in: a property management office and a consulting practice at Level 1, and a SaaS company at Level 2 |
| `data/` | The model, the function and control catalog, and framework crosswalks, as YAML |
| `plugin/` | The optional Claude skill plugin: an assessor and an advisor |
| `tools/` | `check`, which validates the data, templates and example records, and `make-word`, which makes the Word files from the Markdown |

## The model in one table

| Surface | Question | Riskier when |
| --- | --- | --- |
| Data | What does it touch, and what happens to it? | Client or customer information goes in; the vendor keeps it or trains on it; your contract doesn't cover it |
| People | Who sees the output before you review it, how much do they trust it, who is hurt if it is wrong? | It reaches clients or the public; people act on it without checking; a mistake affects someone's money, job or a client's business |
| Capability | What can it do on its own? | It sends, changes or deletes things; it reads content from outside; it acts without a person approving |

The full model, with every rubric, is [data/model.yaml](data/model.yaml).

## Using the data

The YAML in `data/` is the single definition of the model and the control catalog. Templates, the skill plugin and the examples are checked against it. To adapt the model, edit the YAML and run:

```bash
python tools/check
```

`check` needs Python 3.10 or later and PyYAML; it is tested on Python 3.13 and 3.14, and runs on every push.

The Word files in `kit/word/` are made from the Markdown in `kit/`. To change one, edit the Markdown, then run `pip install python-docx==1.2.0 lxml==6.1.3` and `python tools/make-word`.

## Credits and licences

| Path | Licence |
| --- | --- |
| `README.md`, `CHANGELOG.md`, `SECURITY.md`, `docs/`, `kit/`, `examples/` (except the rows below) | [CC-BY-4.0](LICENSE) |
| `data/`, `plugin/`, `tools/`, `.github/` | [Apache-2.0](LICENSE-code) |
| `brand/` | All rights reserved. You may show the mark unchanged to refer or link to Handrail, but not as your own logo or to suggest that Handrail endorses you. |
| `kit/assessment-record.md`, `kit/intake-form.md` (modified from the workbook's skill and intake form) | [Apache-2.0](LICENSE-code) |
| `examples/expected-tiers.yaml` (a test fixture `tools/check` reads) | [Apache-2.0](LICENSE-code) |
| `kit/crosswalk.xlsx`, `docs/crosswalk.md` (generated from `data/`) | [Apache-2.0](LICENSE-code) |
| Copies in `plugin/skills/*/data/` | The licence of the file they copy (for example, `inventory.csv` stays CC-BY-4.0), with the Apache-2.0 parts named in the next row |
| Rubric level wording (inside `<!-- rubric -->` blocks), the default routing roles, and the control and function names in the example records, wherever they appear | [Apache-2.0](LICENSE-code), from the workbook via `data/` (see NOTICE) |

Every CC-BY page ends with a credit line; keep it when you copy a page, and say what you changed.

The function and control catalog in `data/` is modified from the [AI Security Risk Workbook v3.0](https://github.com/jasonmichaelrobbins-arch/-ai-security-governance-workbook) by Jason Robbins (Apache-2.0). Identifiers such as POS-01 and NHI-07 are his workbook's identifiers, kept for traceability; they are not a published standard. Handrail is not endorsed by or affiliated with him.

ISO/IEC 42001 and 42005, the CSA AI Controls Matrix, CSA MAESTRO, SOC 2 and OWASP are cited by identifier, not reproduced. See [NOTICE](NOTICE).

Handrail is written by [Keith Crawford](https://keithcrawford.me). It is guidance, not legal advice, and using it does not make an organization compliant with any standard or law.

<!-- licence-footer -->

---

*Handrail by [Keith Crawford](https://keithcrawford.me). Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). If you adapt this page, keep this line and say what you changed.*
