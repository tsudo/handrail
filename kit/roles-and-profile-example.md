# Roles and profile form: filled example (Level 2)

*Invented organization. No real company is described. It shows roles where a real form has names.*

**Example Manufacturer: who decides about AI**
**Approved by:** Company president **Date:** 2026-12-28

Example Manufacturer has 140 people, one plant and an IT manager. It has no security chief, no lawyer on staff and no committee.

## 1. People

| Role | What they do | Name | Backup |
| --- | --- | --- | --- |
| Program owner | Runs the program; keeps the policy, this form and the AI register current | Operations manager | Quality manager |
| Security reviewer | Assesses each use case and decides the Low ones | IT manager | Operations manager |
| Legal or privacy | Runs impact assessments | HR manager, with the outside lawyer | Outside lawyer |
| Department leads | Decide Medium use cases, with a security review | Leads of production, sales, finance, HR and engineering | Each lead's deputy |
| Business unit heads | Accept the remaining risk of High use cases | Plant manager (there is one unit) | Operations manager |
| Committee chair | Leads the committee, if there is one | No committee | No committee |
| Senior person who decides High uses, if there is no committee | Decides after a written security review; did not ask for the tool and does not accept its risk | Finance director | Quality manager |
| Executive sponsor | Grants Severe exceptions and accepts the remaining risk | Company president | Chair of the board |
| Who can disable a tool immediately | Switches a tool off in an emergency | IT manager | Operations manager |

## 2. Who decides at each tier

| Tier | Who decides | Who accepts the remaining risk | Decision within | Reviewed |
| --- | --- | --- | --- | --- |
| Low | IT manager | Business owner of the use case | 2 working days | Yearly |
| Medium | Department lead, with the IT manager's review | Business owner of the use case | 5 working days | Every six months |
| High | Finance director, with the IT manager's written security review | Plant manager | 15 working days | Quarterly |
| Severe | Exception only: IT manager and finance director, with the company president as sponsor | Company president | 30 working days | Monthly |
| Severe, regulated data on the designed path | Not used: no program for regulated data | Not used | Not used | Not used |

The finance director decides High uses because they do not accept the risk; the plant manager does. If the finance director asked for the tool or is away, the quality manager decides. The HR manager or the outside lawyer also reviews, in writing, when a wrong result could affect a person's money, job or legal position. The outside IT firm may write the security review, but does not decide.

## 3. Limits that need an exception to cross

| Limit | Usual | Yours |
| --- | --- | --- |
| Most sensitive information allowed in an AI tool | Confidential | Confidential |
| Most a tool may do on its own | High: acts within a set list, and a person approves severe actions | Medium: a person approves every change it makes |
| Vendor training on information that is not public | Not allowed | Not allowed |
| A tool's output directly deciding something that matters to a person, such as their job or money | Not allowed | Not allowed |

## 4. What applies to you

| Question | Yes or no | Name in the profile |
| --- | --- | --- |
| Do you develop, fine-tune or ship AI, not only buy it? | No | BUILD |
| Does AI output reach customers, clients or the public, or inform decisions about people? | Yes: drafts of customer quotes | PEOPLE |
| Does health, payment, government ID, biometric, export-controlled or privileged information, or information about minors, reach an AI tool? | No | REG |
| Is AI offered to, or used on, people in the EU? | No | EU |
| Is any use case rated High or Severe? | Not known yet | HIGH |
| Can any tool change things, even with approval, or act as an agent? | Not known yet | AGENT |

**Regulated data we already run a written program for:** None

<!-- licence-footer -->

---

*Handrail by [Keith Crawford](https://keithcrawford.me). Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). If you adapt this page, keep this line and say what you changed.*
