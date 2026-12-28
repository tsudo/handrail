# AI inventory (Level 1)

One row per AI tool, per purpose. This is where the quick-score ratings and the owner's decision live. The spreadsheet version is [inventory.xlsx](inventory.xlsx), with drop-down lists for every rating and decision; [inventory.csv](inventory.csv) is the same columns as plain text. At Level 2 use the [AI register](ai-register.xlsx), which adds exceptions and findings.

*Include AI features inside software you already pay for (meeting notetakers, writing assistants, "copilots"), and any personal accounts people use for work. Those are the ones most often missed.*

| ID | Tool and plan | Used by | Used for | Information that goes in | Sensitivity | Retention | Contract | Audience | Reliance | Impact | Function | Autonomy | Reversibility | Outside content | Disclosure | Trifecta | Tier | Provisional? | Tier as first set up | Owner's decision | Conditions | Exception (who, date, review) | Next review |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AI-01 | | | | | | | | | | | | | | | | | | | | | | | |
| AI-02 | | | | | | | | | | | | | | | | | | | | | | | |

**Column notes**

- **ID:** any short label that stays with the row, such as AI-01.
- **Sensitivity to Function:** the seven quick-score ratings (Low, Medium, High or Severe). Write "(u)" after any rating that rests on an unknown answer.
- **Autonomy, Reversibility, Outside content, Disclosure:** the follow-up ratings from the [worksheet](quick-score-worksheet.md). Write "Not needed" when the follow-up does not apply; a blank means nobody has answered yet. Outside content and Trifecta always apply when Sensitivity or Audience is High or Severe, Disclosure when Audience is, and Autonomy and Reversibility when Function is or the tool is an agent.
- **Trifecta:** "Applies", "Applies (u)" when nobody can confirm that it does not, "Broken" (and the setting that breaks it in Conditions), or "No" (and the leg that is absent in Conditions, such as "no way out"). When Sensitivity and Audience are both Low or Medium the check does not apply: pick "No" and leave Conditions as it is. "Not needed" is not a choice in this column. The spreadsheet has one more column, Reminder, which asks for the setting or the missing leg while Conditions is empty. It never changes the tier.
- **Tier:** the worst of every rating in the row, or Severe if the trifecta applies. Until every question is answered, write "Incomplete", not a tier; one Severe answer is enough to make it Severe. The [glossary](../docs/glossary.md) explains the lethal trifecta.
- **Provisional?:** "Yes" if any answer is unknown or missing.
- **Tier as first set up:** fill this only when a condition lowered the tier, so the row shows both.
- **Owner's decision:** Allow, Allow with conditions, Banned, or Exception. Blank means already in use and not yet decided; put the date 30 days from listing in Next review (see [Level 1](../docs/level-1.md), Step 5). High tiers are "ask first": the owner decides in writing before anyone uses the tool.
- **Next review:** a year for Low and Medium; six months for High; three months for a Severe exception. The policy uses the same dates.

<!-- licence-footer -->

---

*Handrail by [Keith Crawford](https://keithcrawford.me). Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). If you adapt this page, keep this line and say what you changed.*
