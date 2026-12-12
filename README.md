# Restructuring a study library

A portable writing method for turning dense Markdown into lessons you can skim, study and use later. It works one module at a time. It includes an editorial skill, an offline VS Code style, and two small tools for progress and preservation checks.

**[Start a fresh session](PROMPTS.md)** · [Why we are rewriting](PHILOSOPHY.md) · [Writing skill](skills/study-library/SKILL.md) · [Workflow](skills/study-library/references/workflow.md) · [Worked patterns](skills/study-library/references/patterns.md)

## How a session starts

1. **Learn the library.** The first prompt asks the agent to read existing instructions, sample a few files and explain the structure. No edits.
2. **Start the work.** The second prompt brings the same session here. Read the [philosophy](PHILOSOPHY.md) once, then the skill and workflow. The agent checks the selected module's queue and begins a real batch in the original private library.
3. **Resume independently.** Each writer reads the applicable library guides first, then the philosophy, skill and workflow from the same reviewed revision. [The module handoff](PROMPTS.md#continue-in-independent-sessions) supplies the assignment and progress location without relying on chat history. A new chat still needs a launch message.

**Keep every library instruction file untouched.** Do not edit, append to, move or replace one. Do not add a new instruction file or override. The method stays here. Progress is ordinary data stored separately in the private module.

## The reading experience

| When the reader wants to… | What to produce |
|---|---|
| Catch up on a unit quickly | A short briefing with a decision table and direct links to the lessons |
| Understand a difficult subject | A complete explanation built around a concrete case, with the decisive exceptions in view |
| Return months later | Stable filenames and headings, searchable terms, dated figures and primary references |
| Practise a skill | Optional tasks, checklists and questions with expandable answers |
| Decide whether a course is worth taking | A route through the actual material, with a compact selection card when access is limited |

Keep an already clear page light. Rebuild dense prose from the original and the relevant evidence. Check the conditions supporting each conclusion. A stylish rewrite that loses a qualification has failed.

## What travels with the method

| File | Purpose |
|---|---|
| [PHILOSOPHY.md](PHILOSOPHY.md) | The reader, the purpose and how to decide what each individual page needs |
| [SKILL.md](skills/study-library/SKILL.md) | Short instructions to read for each assignment |
| [Workflow](skills/study-library/references/workflow.md) | Scope, batching, independent progress, link checks, preview and handoff |
| [Patterns](skills/study-library/references/patterns.md) | Original, fictional examples for technical, practical, rule-based and course writing |
| [Preview CSS](skills/study-library/assets/preview.css) | The enhanced built-in Markdown preview, with light and dark styles |
| [Progress tool](skills/study-library/scripts/progress.py) | Read-only inventory by default. Only an explicit record operation updates module data. |
| [Preservation check](skills/study-library/scripts/check.py) | Compare a source file and its revision for structural losses |

An agent can read the skill directly from this repository. If using a local copy, keep the root philosophy available beside the skill tree. No installation, paid API or generated website is required. A checkout with Python 3.9+ can run the tools. A connector-only session can use the manual procedure in the workflow. No tool here commits, pushes or rewrites lessons.

## Privacy and verification

This repository is public. Keep the library, before-copies, identities, work logs and credentials in the private workspace. Treat example text as illustrative, never as evidence for another subject. Review the chosen revision before running scripts.

To test the tools against the included synthetic fixtures, run `python3 -m unittest discover -s tests -v` from this repository. The checks help find omissions. A person or agent must still compare claims, calculations, questions and rendered navigation with the source.
