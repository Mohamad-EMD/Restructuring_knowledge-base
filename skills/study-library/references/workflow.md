# Working one module at a time

## Context for every writer

Read the applicable library and module guides first. Then read [the philosophy](../../../PHILOSOPHY.md) once in each fresh writing session, followed by the [skill](../SKILL.md) and this workflow. Every writer needs this context, including one taking over a partly completed module. The reader wants a fast first pass, a clear explanation where knowledge is missing and a reliable reference later.

**When coordinating sessions**, give each writer a private handoff with the exact repository, module folder, working branch or baseline, permitted save actions, reviewed kit revision and progress location. Use the [continuation template](../../../PROMPTS.md#continue-in-independent-sessions). Include the purpose and direct path to the philosophy. Keep handoffs outside library instruction files. Assume no shared chat history.

**For each file**, decide what the reader needs to learn and where the current explanation falls short. Choose the treatment independently. The work queue establishes order and records progress. It never dictates a page layout or how much text to rewrite.

## Boundaries and first run

The target is the owner's original private module. The method and tools live outside it. Use a local checkout or a connected repository with write access. Never transfer private material, filenames, prompts, logs or state into this public kit. Keep scratch files private. No paid services or new external research are needed.

Read the applicable instructions without changing them. No setup step edits an instruction file, creates an override, changes a project prompt or installs a background job. Check the owner's current request for the exact permission to write, commit or push. If two sessions are running, assign each a different module. Keep one writer per module.

**First active run.** Confirm the baseline revision and existing edits. With a checkout, keep the tools in a separate folder and inspect the scripts before running them. When the owner asks for setup across the library, a read-only inventory can cover all modules. Make content changes only within the assigned module. Let each other module initialise progress on its own first completed item.

**Subsequent runs.** After the session reading above, check the module’s own progress and next source. Skip other modules. A fresh session needs no prior chat. Work in small batches, typically two to four items or one long course. Finish a coherent item before changing contexts. Avoid promises about account capacity or elapsed time. Estimate from accepted work.

## Find the next file

The scripts require Python 3.9+ and only the standard library. The following commands assume a shell in the external `skills/study-library` directory. Supply the approved paths. The first two commands are read-only.

```sh
python3 scripts/progress.py "/path/to/private-library" --limit 1
python3 scripts/progress.py "/path/to/one-module" --limit 3
```

- Select numbered lessons in order, including 000. Nested units use their own directories. Flat modules use the numbered part ranges in the existing module map. Keep an introductory singleton as its own entry.
- Create `briefing.md` in a completed multi-lesson unit or `part-NN-briefing.md` beside flat lessons. Never overwrite unrelated files with these names. A single-item orientation needs no redundant summary. If the queue shows a summary as waiting, complete or resolve its inputs first.
- Review all course notes, even when there is no full course text. Use the access field in the source, regardless of provider reputation. Work through the course list independently of the lesson workload. An explicit course request may jump ahead.
- Finish with `03-lessons/reading-map.md` linking units, introductions, courses and appendices by relative path within the module. Maintain any affected appendix entries and course or research indexes during the work. Check that each entry still reaches the right heading. Keep original research and build instructions intact.
- If a map disagrees with the actual filenames, resolve the discrepancy from local evidence or flag it. Do not infer missing files or rewrite a guide.

The queue lists a few actionable items in order. A briefing becomes actionable after its members are recorded. A changed result requires review against the last accepted version. Avoid starting a second edit on a file with unrelated local changes.

## Editing and quality checks

Preserve a private before-copy outside the publishing tree or read the source at the recorded Git revision. Never replace other people's edits. Revise the actual file at its original path. Avoid separate short and long production editions.

```sh
python3 scripts/check.py "/private/before.md" "/path/to/revised.md"
```

The check flags changed standard figure and glossary rows, checklist omissions, missing evidence types, fewer expandable items, common lost inline links and retired headings. It is deliberately conservative. Review false positives, such as a navigation change, against the source. It cannot prove meaning, detect every Markdown variant or validate external pages.

Search for incoming links to each edited filename and its anchors. Inspect the referenced fragment in the rendered revision and verify any mention of “section N”. Prefer retaining the original heading when a link depends on it. Compare links from indexes and appendices. Confirm the change is readable at laptop width and that the main lesson survives without CSS. For a difficult rule, read the summary alone and check a case where a single condition changes the conclusion.

## Saving progress

After checking each item, record its exact module-relative path. These example names are fictional. Use the path printed for the real module.

```sh
python3 scripts/progress.py "/path/to/one-module" --record rewrite "03-lessons/u01-basics/001-example.md"
python3 scripts/progress.py "/path/to/one-module" --record hold "03-lessons/u01-basics/002-example.md" --note "Conflicting effective dates"
```

Only `--record` writes data. It updates one module's `.study-progress.json`, which contains relative paths, decisions, checksums and optional short hold reasons. It never edits content, instructions or Git history. Use `keep`, `light` or `rewrite` for lessons. Courses also accept `card`. Use `brief` for a finished briefing and `index` for a completed reading map. Recording a reviewed result again releases its hold. A change to a recorded input reopens dependent summaries. Keep the state file with the private work when saving a batch.

### With a GitHub connector and no checkout

Use the same queue order manually from directory listings and the module guide. Fetch only the assigned source files and targeted references. Review each change against the original blob. If no Python runner is available, make the same checks manually and label them as manual. No script execution is required to start.

Keep the same private progress file keyed by module-relative path. For example, an item can carry `{"action":"light","source_revision":"<original commit>"}`. Where possible include a SHA-256 of the finished file bytes under `sha256`. Without hashes, check the file history since acceptance before skipping an entry. Review dependent summaries after any change. A later scripted session may ask for a one-time review of manually recorded summaries. Never send progress to this public repository.

## Save and continue

Check the diff against the starting revision. It should contain only the selected content, linked navigation or appendices, authorised preview files and that module's progress. Confirm all instruction files and research are unchanged. If authorised to commit, stage only the intended paths and follow the target's commit rules. On a shared branch recheck the latest head, reapply only non-overlapping edits and never force-push. Where writing or publishing is unavailable, keep a private patch and report exactly what is pending.

End with the module, completed paths, checks, holds, saved revision or local status, and next work item. A session that encounters an already complete module should report completion rather than rewriting it again.

## Optional VS Code setup

Plain Markdown works immediately. When the owner requests the enhanced preview, copy `assets/preview.css` to `.vscode/study-preview.css` in the folder opened as the VS Code workspace. If that folder lacks a settings file, create `.vscode/settings.json` with the following data.

```json
{
  "markdown.styles": [".vscode/study-preview.css"]
}
```

If settings already exist, preserve them. Only merge the relative path into the existing list if authorised, keeping unrelated entries and comments. Avoid duplicate styles. A full-library workspace uses the root settings. A module opened by itself needs its own workspace settings for the same appearance. Only one session should own root preview setup. Press **Ctrl+Shift+V** to check the result.
