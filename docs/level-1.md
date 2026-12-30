# Level 1: know and decide

*The level wording inside the rubric blocks on this page comes from `data/model.yaml`; for six questions and the data classes it is adapted from the AI Security Risk Workbook v3.0 by Jason Robbins and stays Apache-2.0. See NOTICE.*

## Do this today

<!-- today -->
1. **Name one person who decides which AI tools are allowed. Then write down every AI tool anyone uses for work.** Include personal accounts, and AI features inside software you already pay for.
2. **Stop this first:** client or regulated information (health, payment, government ID, anything about children) going into personal accounts, or into any plan that trains on it (the vendor uses what you type in to improve its AI).
3. **Stop this next:** anything that sends, posts, changes or deletes things by itself. If it answers your phone or messages, have a person or voicemail ready to take over first. Then switch that part off until you have looked at it.
4. **Give every other tool already in use 30 days.** By day 30 each tool has a decision, or its use stops.
5. **Tell everyone today** about lines 2 and 3, and who to ask before using a new tool.
<!-- /today -->

## The afternoon

For small teams that buy AI tools rather than build them. You end up with four documents, five if anything AI produces reaches your clients.

**Plan on about four hours for four tools, each used for one purpose.** The times below are for that. Each extra row (a tool used for a second purpose, or a fifth tool) adds about 30 minutes. Three things wait until within 30 days: the last two vendor questions (who else gets your data, and where it is stored), the switch-off steps on the incident card, and the full staff briefing (a short message is enough for line 5 today). None changes a rating.

Two filled-in versions are there if you want to see one: a [four-person property management office](../examples/property-office/README.md) and a [five-person consulting practice](../examples/consulting-practice/README.md). Unfamiliar words are in the [glossary](glossary.md).

| Step | Time for four tools |
| --- | --- |
| 0. Read this page and skim the worksheet | 10 minutes |
| 1. Name the owner | 5 minutes |
| 2. List every AI tool | 30 minutes |
| 3. Check each vendor's terms, questions 1 to 3 | 70 minutes (15 per tool; 20 for an AI feature inside software you already pay for, which has its own terms) |
| 4. Score each tool, checking settings in each admin console | 60 minutes (15 per tool) |
| 5. Decide | 20 minutes (5 per tool) |
| 6. Write the policy, starting from the example | 20 minutes |
| 7. Incident card: who to call | 10 minutes |
| 8. Client disclosure, if AI output reaches clients | 15 minutes |
| **Total** | **about 4 hours** |

## Step 1: Name the owner

Pick one person who decides whether an AI tool is allowed and on what terms, and a backup. Write both names in section 3 of the policy ([Word file](../kit/word/ai-use-policy-level-1.docx), [Markdown](../kit/policy.md)).

## Step 2: List every AI tool

Fill one row of the [inventory](../kit/inventory.xlsx) per tool and purpose. The spreadsheet has drop-down lists and works out the tier for you; the [Markdown version](../kit/inventory.md) has the same columns. Ask everyone; don't guess. Include:

- standalone AI tools, and which plan each is on (free, personal, business);
- AI features inside software you already pay for: meeting notetakers, writing assistants, "copilot" buttons in email and documents;
- personal accounts people use for work.

A tool used two ways, such as a chat assistant for internal research and for client drafts, gets two rows.

## Step 3: Check each vendor's terms, questions 1 to 3 (15 minutes per tool)

For each tool, answer questions 1 to 3 of the [vendor terms check](../kit/vendor-terms-check.md): training, retention and the data processing agreement. Those three set two of your ratings. The [plan-tiers guide](plan-tiers.md) says where vendors usually put each answer. Questions 4 and 5 can wait up to 30 days. If you cannot find an answer, send the vendor the [ready email](../kit/vendor-email.md).

## Step 4: Score each tool (15 minutes per tool)

Use the [quick-score worksheet](../kit/quick-score-worksheet.md): seven questions, plus follow-ups when a tool handles confidential information, can act on its own, answers people outside your organization, or produces output that reaches clients. Rate each tool as it is set up today, and check the settings the worksheet asks about in the tool's admin console as you go. The worst rating, follow-ups included, is the tool's tier. If you will use the client disclosure in Step 8, rate Disclosure High for now and update it in Step 8. Copy the ratings into the inventory. If its Tier column says Incomplete, a question has no answer yet; pick "Not needed" for a follow-up that does not apply. The Trifecta column has no "Not needed": pick "No" when it does not apply.

<!-- rubric: data.sensitivity -->
- **Low:** Public information only.
- **Medium:** Internal business information that is not sensitive.
- **High:** Confidential information such as strategy, proprietary code, or customer and employee personal data held under contract.
- **Severe:** Regulated information such as health data, payment or financial account data, government IDs, biometrics, export-controlled data, data about minors, or privileged client material.
<!-- /rubric -->

*Above: the first question, as an example. Client material under an NDA is Confidential, so a tool that handles it starts at High on this question.*

## Step 5: Decide (5 minutes per tool)

The owner decides each tool once, by tier, and records one of four decisions: Allow, Allow with conditions, Banned, or Exception.

| Tier | Usual decision |
| --- | --- |
| Low | Allow |
| Medium | Allow with conditions |
| High | Ask first: the owner decides in writing before anyone uses it: Allow with conditions, or Banned |
| Severe | Banned, unless the owner grants a written, time-limited Exception. One case can be allowed without an exception; see "Regulated data your firm already handles" below |


**Regulated data your firm already handles.** A health practice or a financial adviser handles regulated data every day. A tool rated Severe *only* because of question 1 can be allowed with conditions, without an exception, when every one of these is true and written in the Conditions column:

- your firm already runs a written program for that data (for example HIPAA policies for a practice);
- the vendor has signed the agreement the law needs for that data (for example a business associate agreement) and its terms rule out training on it;
- no other rating is Severe, and the trifecta check found no outside content or no way out;
- the tool is limited to the records each task needs, and its retention is set;
- someone other than the person asking for the tool has read the agreement and checked the settings, and signs the row with the owner.

Review it every three months. If any item stops being true, the tool is Severe again and needs an exception. At Level 2 this is the designed path in the policy.

**If most of your list is Severe, that is normal on a first pass.** Take the Severe uses in this order:

1. Client or regulated information going into personal accounts, or into a plan that trains on it. Stop it today. If you do not know whether the plan trains on it, treat it as if it does. Often the same tool on a business plan solves it.
2. Anything that sends, posts, changes or deletes things by itself. Switch that part off, then score it again.
3. The rest.

**Already in use, not yet decided.** People are using tools today that you have not decided on. Stopping all of them at once sends the use out of sight, so give them time:

- Add the tool to the inventory within a week of finding it. Leave "Owner's decision" blank and put the date 30 days from the day you listed it in "Next review".
- Until that date, people may go on using it as they do now, except for the first two kinds in the list above, which stop today.
- By that date the owner decides, or the use stops. The 30 days are time to decide, not an approval.
- A tool nobody uses yet gets no 30 days. It waits for a decision.

Level 2 gives such tools the same 30 days, in section 6 of its [charter](../kit/charter.md).

Write the decision and any conditions in the inventory. A High tool is decided once per tool and purpose; after that, everyday use under the conditions needs no further asking.

**If a condition lowers a rating**, such as switching off automatic sharing or web browsing, score the tool again with the condition and keep both tiers in the inventory ("Tier as first set up"). Do this whenever the tier depends on a setting, even one that was already off when you checked. The decision holds only while the condition does.

## Step 6: Write the policy (20 minutes)

Fill the Level 1 sections of the [policy](../kit/policy.md). The approved and banned list comes straight from the inventory. There is a [Word file with only those sections](../kit/word/ai-use-policy-level-1.docx): fill the yellow parts. Starting from an [example policy](../examples/property-office/policy.md) is faster.

## Step 7: Prepare for something going wrong (10 minutes now)

Fill the contacts on the [incident card](../kit/incident-card.md) now ([Word file](../kit/word/incident-card.docx)). Add how to switch off each tool within 30 days; the card says where the switch usually is.

## Step 8: If AI output reaches clients (15 minutes)

Use the [client disclosure language](../kit/client-disclosure.md) in your engagement letters or terms, and ask before recording client meetings. This applies even when someone on your team reviews the output before the client sees it. Once the wording is in use for new engagements and has been sent to current clients, and for a notetaker once auto-join is limited and consent is asked, change Disclosure to Medium in the inventory; the tier may drop.

## Within 30 days

- Vendor terms questions 4 and 5 for each tool.
- Switch-off steps for each tool on the incident card.
- Share the [staff briefing](../kit/staff-briefing.md) ([Word file](../kit/word/staff-briefing.docx)).
- A decision for every tool that was already in use when you started.

## Then

Review each tool on the date in its inventory row: a year for Low and Medium, six months for High, three months for a Severe exception. Review sooner when someone wants a new tool or a vendor changes its terms. Move to [Level 2](level-2.md) when customers start asking how you govern AI, when you have more than one decision-maker, or when you build AI yourself.

If you hire, lend, rent out homes, insure or treat patients in a place on the [laws and dates](laws-and-dates.md) page, read its row before you use AI for those decisions.

<!-- licence-footer -->

---

*Handrail by [Keith Crawford](https://keithcrawford.me). Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). If you adapt this page, keep this line and say what you changed.*
