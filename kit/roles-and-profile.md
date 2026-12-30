# Roles and profile form (Level 2)

*Template. Replace the bracketed text. Delete these italic notes when you are done. One person can hold several roles; what matters is that each line has a name. A filled example is in roles-and-profile-example.*

*This form holds the same answers as `roles.md` and `profile.yaml`. If you use the optional Claude skill or `tools/check`, copy the answers into `profile.yaml`, which is the file they read.*

**[Organization name]: who decides about AI**
**Approved by:** [name, role] **Date:** [date]

## 1. People

| Role | What they do | Name | Backup |
| --- | --- | --- | --- |
| Program owner | Runs the program; keeps the policy, this form and the AI register current | [name] | [name] |
| Security reviewer | Assesses each use case and decides the Low ones. If an outside IT firm writes the review, name the person on your own staff who decides | [name] | [name] |
| Legal or privacy | Runs impact assessments | [name] | [name] |
| Department leads | Decide Medium use cases, with a security review | [names] | [names] |
| Business unit heads | Accept the remaining risk of High use cases | [names] | [names] |
| Committee chair | Leads the committee, if there is one | [name] | [name] |
| Senior person who decides High uses, if there is no committee | Decides after a written security review; did not ask for the tool and does not accept its risk | [name] | [name] |
| Executive sponsor | Grants Severe exceptions and accepts the remaining risk | [name] | [name] |
| Who can disable a tool immediately | Switches a tool off in an emergency | [name] | [name] |

## 2. Who decides at each tier

*The roles in brackets are the usual ones. Make this table match section 10 of the policy. The CISO (chief information security officer) is whoever answers for security in your organization; if nobody has the title, name the person who does the job. Use the last row only if section 4 names a program for regulated data.*

| Tier | Who decides | Who accepts the remaining risk | Decision within | Reviewed |
| --- | --- | --- | --- | --- |
| Low | [Security reviewer] | [Business owner of the use case] | [2] working days | Yearly |
| Medium | [Department lead with security review] | [Business owner of the use case] | [5] working days | Every six months |
| High | [AI governance committee, or one named senior person who neither asked for the tool nor accepts its risk, with a written security review] | [Business unit head] | [15] working days | Quarterly |
| Severe | Exception only: [CISO and whoever decides High, with an executive sponsor] | [A named executive] | [30] working days | Monthly |
| Severe, regulated data on the designed path | [Whoever decides High, with the CISO] | [Business unit head] | [30] working days | Quarterly |

When one person decides High, name a backup who passes the same test and decides when that person has a conflict or is away. HR or legal also reviews, in writing, when a wrong result could affect a person's money, job or legal position. An outside IT firm may write the security review, but someone on your own staff decides, even for Low uses.

## 3. Limits that need an exception to cross

*These are the ceilings. Keep the usual limit or write a stricter one; a looser one does not count.*

| Limit | Usual | Yours |
| --- | --- | --- |
| Most sensitive information allowed in an AI tool | Confidential | [Confidential, Internal or Public] |
| Most a tool may do on its own | High: acts within a set list, and a person approves severe actions | [High, Medium or Low] |
| Vendor training on information that is not public | Not allowed | Not allowed |
| A tool's output directly deciding something that matters to a person, such as their job or money | Not allowed | Not allowed |

## 4. What applies to you

*These are the triggers. Level 2, Step 2 says what each one adds. Answer the last two after you have assessed your tools.*

| Question | Yes or no | Name in the profile |
| --- | --- | --- |
| Do you develop, fine-tune or ship AI, not only buy it? | [Yes / No] | BUILD |
| Does AI output reach customers, clients or the public, or inform decisions about people? | [Yes / No] | PEOPLE |
| Does health, payment, government ID, biometric, export-controlled or privileged information, or information about minors, reach an AI tool? | [Yes / No] | REG |
| Is AI offered to, or used on, people in the EU? | [Yes / No] | EU |
| Is any use case rated High or Severe? | [Yes / No / Not known yet] | HIGH |
| Can any tool change things, even with approval, or act as an agent? | [Yes / No / Not known yet] | AGENT |

**Regulated data we already run a written program for:** [None, or the data, the law and who owns the program]

<!-- licence-footer -->

---

*Handrail by [Keith Crawford](https://keithcrawford.me). Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). If you adapt this page, keep this line and say what you changed.*
