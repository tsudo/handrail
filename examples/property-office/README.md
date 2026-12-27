# Worked example: a property management office at Level 1

*Invented organization. No real office, vendor or tenant is described. Licensed CC-BY-4.0.*

Example Property Office is four people who look after rented homes for the owners: a manager, two property managers and an administrator. Tenants' names, addresses, arrears and complaints pass through the office every day. Rental applications bring government IDs and bank statements. A property owner asked "does any of this go into AI chat tools?", and the manager set aside an afternoon to find out.

## The first day

The list had five uses, and four came out Severe as first set up. The manager took them in the order Handrail gives:

1. **Stopped the same day:** two staff pasting tenants' messages into personal chat accounts (PO-01).
2. **Switched off next:** the reply assistant that answered tenants and opened work orders by itself (PO-03), and the scoring of rental applicants (PO-04).
3. **Given 30 days:** a writing helper used only on internal notes (PO-05). Nobody knows its plan yet, so the manager sent the vendor the [five questions](../../kit/vendor-email.md).

## The documents

| Document | File |
| --- | --- |
| Policy, with the approved and banned list | [policy.md](policy.md) |
| Inventory with quick scores and decisions | [inventory.xlsx](inventory.xlsx), also as [CSV](inventory.csv) |
| Vendor terms checks | [vendor-terms-checks.md](vendor-terms-checks.md) |
| Incident card | [incident-card.md](incident-card.md) |

## What the scores showed

| ID | Tool | Tier | Decision | Why |
| --- | --- | --- | --- | --- |
| PO-01 | Chat assistant, personal accounts | Severe | Banned | Consumer terms allow training and there is no data processing agreement |
| PO-02 | Chat assistant, business plan | Medium | Allow with conditions | Only property details that will be published anyway |
| PO-03 | Reply assistant in the property software | High (was Severe) | Allow with conditions | Tenants' details keep it High. With automatic sending on, it held tenant data, read outside messages and replied by itself: the lethal trifecta |
| PO-04 | Applicant scoring | Severe | Banned | IDs and bank statements are regulated data, and a wrong score can cost someone a home |
| PO-05 | Writing helper, plan not confirmed | Severe (provisional) | Not yet decided; decide by 2026-12-02 | Nobody knows whether it trains on what it reads |

**Why PO-04 has no way through.** Regulated data a firm already handles can sometimes be allowed without an exception, but only when that is the single Severe rating. Here the effect on applicants is Severe too. Some places also have laws on using AI for housing decisions; see [laws and dates](../../docs/laws-and-dates.md).

## What tenants are told

The footer of every reply that starts as an AI draft: "Our office uses an AI tool to help draft replies. A person reads and sends every one. Your details are not used to train it."

## The answer to the property owner

"Yes, for drafting, on business terms that do not let the vendor train on the information. A person reads every reply before it goes out. We do not use personal accounts, and we do not use AI to choose tenants."

<!-- licence-footer -->

---

*Handrail by [Keith Crawford](https://keithcrawford.me). Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). If you adapt this page, keep this line and say what you changed.*
