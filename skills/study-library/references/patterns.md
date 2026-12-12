# Choosing the right reading structure

Start with the reader’s goal in [the philosophy](../../../PHILOSOPHY.md). Choose, combine or omit these patterns according to the specific lesson or course. The examples below are fictional. Adapt the reasoning to the supplied source. Keep its language, dates, terms and limitations wherever precision matters.

## A technical decision

**Dense draft**

The request processor should use fixed validation before interpretation and check the candidate against available records and unresolved attributes, with escalation when appropriate.

**Reader version**

A reader asks for “the illustrated edition.” Your catalogue has two illustrated editions, one in English and one in Arabic. Both catalogue IDs are real. Which one can you reserve?

> Finding a valid record answers the catalogue question. The customer still has to choose a language.

| Request | What the system knows | Next step |
|---|---|---|
| Exact edition ID and complete details | One approved match | Prepare a draft. |
| Description with one supported match | A suggested edition | Verify the edition against the supplied words. |
| Illustrated edition, language missing | Two supported matches | Keep both IDs. Ask which language. |
| Catalogue unavailable | No reliable result | Save the failed lookup for recovery. |

A language model can help find both candidates. Even a perfectly formatted answer cannot tell you which language the reader intended. If the same request arrives twice, reopen the original review.

**Writer check** — Follow one record through the section. Check a second case where a valid choice is still unwarranted. Keep any general claim about frequency or performance tied to its original evidence.

## A procedure with a failure path

Start with the observed symptom. Follow the same work through the normal case, the changed input and the interrupted case. Give each state evidence and a next action.

| Your transfer log | What the evidence establishes | What remains open |
|---|---|---|
| Prepared | A local file exists | Has the destination seen it? |
| Receipt missing | The response did not arrive | Check the destination before another attempt. |
| Stored, private | The correct file exists in private storage | Public release still needs its own approval and evidence. |

A useful headline might be **A missing receipt leaves the outcome open**. Avoid a heading that turns a possibility into a guarantee.

## A rule, threshold or calculation

State who the rule covers, its time period and the quantity being measured. Use comparable cases. Show the documents that establish the result. Keep the rule and the result of applying it visibly separate.

**Fictional example [E]** — A workshop waives a fee for registered students booking up to and including four places in one term. Five places require review.

| Booking | Result | Why |
|---|---|---|
| Registered student, four places | Fee waived | Equality is included. |
| Registered student, five places | Review | The example does not specify what happens after review. |
| Guest, two places | Unknown | The waiver says nothing about guests. |

A briefing can say “Check registration and the number of places booked this term.” It would mislead readers to say “The first four places are free.” Leave the decisive condition beside every actionable shortcut. Label the example as fictional even if a real source contains a similar number.

## A concept or market update

Use a recognisable title someone can search for later. Open with a familiar assumption, explain what changed and when, then show how the decision changes in one concrete case. Define the mechanism, give its limits, and separate demonstrated changes from forecasts. Keep figures beside their dates and sources. Avoid inventing a historical comparison where the research gives only a current snapshot.

## Courses

**Full access.** Start with what the reader can accomplish and which chapters to choose. Give the complete sequence, links, prerequisites, access and costs. Carry an example through the stages and show how to check the result. Keep each chapter's distinctive ideas. Distinguish an estimate for watching a course from time spent doing exercises. Preserve edition mismatches and the limits of what was actually examined.

**Outline only.** A card can lead with “Read the section on comparing suppliers if you already have quotes.” Then show what the syllabus actually promises, overlap with local lessons, time, price, requirements, provider link, date and unknowns. Retain the syllabus and useful self-study ideas below. A named instructor is insufficient evidence of individual feedback. Do not present a suggested exercise as an enrolled assignment.

**Partial or unavailable.** Say exactly what was accessible. Teach only from that material. Keep useful selection criteria and precise links. Never infer missing lessons from their titles.

## A briefing for a whole unit

Start with the one situation that makes several lessons relevant. Let the reader recognise a decision quickly.

| If you are deciding… | Read | Find out |
|---|---|---|
| Which edition was requested | The catalogue lesson | What counts as enough information |
| Whether a transfer finished | The delivery lesson | What the receipt actually proves |
| When a waiver applies | The eligibility lesson | Whose booking and which term count |

Replace the middle column with working links to every member of the real unit. Flag any prerequisite that must be resolved before work starts. Keep at most a few durable takeaways. Confirm every claim against its lesson. A reader can follow a link for detail without being told it is safe to ignore an unresolved condition.

## Markdown for the built-in preview

Keep the page readable as plain text. For a longer lesson, a short introduction, a callout for the central idea or a compact line of section links can help. Use only the elements that improve this page. Use ordinary headings and tables of two or three columns where practical. Place detailed evidence tables in Reference if they interrupt the explanation.

```markdown
<details>
<summary>Why keep both catalogue entries?</summary>

Both fit the words supplied. Only the reader can resolve the missing language.

</details>
```

Preserve original translation text. For mixed scripts, use a short inline span such as `<span dir="rtl" lang="ar">النسخة المصورة</span>` beside the Latin ID. Inspect the rendered order and punctuation. Do not require a web app, remote fonts or a preview extension.
