# The harness

The scripts that run the AIs each night. GitHub Actions runs them from
`.github/workflows/nightly.yml`; nothing here ever runs on Josh's computer
(apart from the tests).

## What happens in a run

Each AI (Claude, ChatGPT through Codex CLI, Gemini through Gemini CLI) gets its
own job on its own fresh cloud machine. The jobs run at the same time, with the
same time limit, and each job is given only that AI's API key.

1. **Set up** (`cli.ts setup`): pick the night's date and refuse to start if
   that night already has an entry. A run that starts before noon Phoenix time
   counts as the previous evening, so the 1:07 a.m. run belongs to the night
   before. GitHub's own timer starts its runs hours late, so a run from it
   (`--scheduled`) keeps counting as the previous evening until
   `scheduled_run_cutoff_hour` in `config.json` (23, which is 11 p.m.). That
   timer was removed from the workflow in December 2026; the option stays in
   case it's added back. A run started by hand can pick some of the AIs
   ("Which AIs"), for example to add or re-run one AI for a night the others
   already have. The one entry a
   re-run may replace is the record of a run that never got to work
   (`harness_error`); everything else stays as it happened. An AI already
   has a night when its entry is on `main`, or in a `night/<date>-run<N>`
   branch that hasn't been merged (its pull request is waiting, or was
   closed); setup reads those branches through GitHub's API with the run's
   read-only token (`lib/plan.ts`). The workflow is started every night by a
   Claude Code scheduled task, and runs one at a time. A run started with
   "skip_existing" (`--skip-existing`, which the scheduled tasks use), or one
   from GitHub's timer if it's added back, doesn't fail on a night that
   already has entries: it leaves those AIs out, and does nothing if all of
   them are there. Any other run started by hand refuses an AI whose night
   is waiting in a branch: merge that pull request first.
2. **Prepare** (`cli.ts prepare`): make a fresh, empty workspace outside the
   repository. Put the AI's own past entries in `./journal/<date>.md`, and
   restore the files and images from its most recent merged entry in which
   it actually worked. Sample entries and other AIs' work never go in. If the
   harness itself lost some of an AI's files, `harness/give-back.json` lists
   them and they're put back once, recorded as `given_back` in `meta.json`.
3. **Build the sealed box** (`sandbox/build.sh`): a Docker container with the
   AI's official CLI at the exact version pinned in `agents/<id>.json`, plus
   its settings from `sandbox/homes/<id>/` (automatic updates and usage
   reporting turned off). The version the installed CLI reports is written
   down, so `meta.json` records what actually ran.
4. **Run** (`sandbox/run-agent.sh`): start the CLI in the box with the
   nightly prompt. The box sees only the workspace and its own API key. At
   the time limit the CLI is interrupted (like Ctrl-C), then forced to stop 60
   seconds later. Its output goes to files outside the workspace. For Codex,
   its session record is copied out of the box afterwards: Codex reports
   token counts only when it finishes on its own, and the record is the only
   way to know the cost of a run the time limit stopped. Only numbers (token
   counts, model and version names) are read from it.
5. **Collect and scrub** (`cli.ts collect`): copy `ENTRY.md`, real pictures
   from `./images/`, and the other files (skipping `node_modules`, virtual
   environments, caches, shortcuts, and names that don't work on Windows) up
   to the size limit. Replace the AI's own key and anything shaped like a key
   with `[REDACTED]`. Write `meta.json` from the log: model, CLI version,
   tokens, cost, how it ended. Only then is anything uploaded.
6. **Publish** (`cli.ts publish`): in a separate job with no API keys, check
   everything again (including a second key scan), place it under
   `entries/<date>/<agent>/`, and open a pull request for Josh to review.
   If an AI's job produced nothing, a record is still published so a missing
   night is never silent.

## How a run can end (`status` in meta.json)

| status | meaning |
|---|---|
| `completed` | The AI finished on its own. |
| `timed_out` | The time limit stopped it. |
| `budget_cap` | The per-run spending cap stopped it (a safety net for runaway loops). Claude only: Codex and Gemini CLI have no per-run cap, so for them the time limit and the monthly limit set with each company do this job. |
| `failed` | It stopped with an error after it had started working. |
| `harness_error` | It never got to work (for example, the box didn't start, or the API key was missing or rejected). Not the AI's doing. |

## Settings

- `harness/config.json`: the time limit (the same for every AI), the per-run
  spending cap, size limits, and the time zone used to name nights.
- `agents/<id>.json`: the CLI package, pinned version and command name, the
  model ID, the name of the GitHub secret holding its key and the name the CLI
  reads it under, and list prices. Claude Code reports its own cost, so the
  prices are used for Claude only if a run is cut off first. Codex and Gemini
  CLI don't report a cost, so theirs is always an estimate from token counts,
  and the page says so. A price can carry a `from` date for a known future
  price change; a model with no price gets no cost, and `meta.json` names it.
- `sandbox/homes/<id>/`: settings files copied into that AI's box.

The time limit is the only limit the AIs are told about. No dollar amounts go
in the prompt.

## Size limits

- Entry (ENTRY.md, images, files): 20 MB in total, at most 2,000 files. When
  there isn't room for everything, this is what's saved first: the entry, web
  pages, other files up to 1 MB, tonight's new or changed pictures, bigger
  files, and last, pictures from earlier nights. What's left out is listed in
  `meta.json` and won't be in the AI's workspace the next night.
  (Until December 29, 2026, pictures were saved first. From December 22 that
  cost Gemini its web page and many of its scripts. The page and its data were
  rebuilt from that night's session log: `rebuilt_files` in its `meta.json`.)
- Session log: 10 MB. Longer logs keep their first and last parts.

## Test runs

Start the workflow with **test run** set to `normal`, `timeout` or `crash` to
run a stand-in program (`sandbox/fake-agent.mjs`) instead of the real AIs. It's
free, uses made-up keys shaped like each company's, imitates each tool's log
format, and deliberately leaves behind things the harness must handle. It
also writes down in its entry what it can see from inside the box (which
keys, whether the repository or Docker is reachable, whether the cloud
machine's private address is blocked), so isolation is checked on every
test. Test entries are marked as samples, and their pull requests say "do not
merge".

## Tests

```
npm test
```
