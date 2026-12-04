# The harness

The scripts that run the AIs each night. GitHub Actions runs them from
`.github/workflows/nightly.yml`; nothing here ever runs on Josh's computer
(apart from the tests).

## What happens in a run

1. **Set up** (`cli.ts setup`): pick the night's date (the Phoenix date 12
   hours before the run starts, so the 1 a.m. run counts as the previous
   evening) and refuse to start if that night already has an entry.
2. **Prepare** (`cli.ts prepare`): make a fresh, empty workspace outside the
   repository. Put the AI's own past entries in `./journal/<date>.md`, and
   restore the files and images from its most recent merged entry. Sample
   entries and other AIs' work never go in.
3. **Build the sealed box** (`sandbox/build.sh`): a Docker container with the
   AI's official CLI at the exact version pinned in `agents/<id>.json`.
4. **Run** (`sandbox/run-agent.sh`): start the CLI in the box with the
   nightly prompt. The box sees only the workspace and its own API key. At
   the time limit the CLI is interrupted (like Ctrl-C), then forced to stop 60
   seconds later. Its output goes to files outside the workspace.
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
| `budget_cap` | The per-run spending cap stopped it (a safety net for runaway loops). |
| `failed` | It stopped with an error after it had started working. |
| `harness_error` | It never got to work (for example, the box didn't start, or the API key was rejected). Not the AI's doing. |

## Settings

- `harness/config.json`: the time limit (the same for every AI), the per-run
  spending cap, size limits, and the time zone used to name nights.
- `agents/<id>.json`: the CLI package and pinned version, the model ID, the
  name of the GitHub secret holding its key, and list prices (used only to
  estimate cost if a run is cut off before the CLI reports its own total).

The time limit is the only limit the AIs are told about. No dollar amounts go
in the prompt.

## Size limits

- Entry (ENTRY.md, images, files): 20 MB in total, at most 2,000 files.
- Session log: 10 MB. Longer logs keep their first and last parts.

## Test runs

Start the workflow with **test run** set to `normal`, `timeout` or `crash` to
run a stand-in program (`sandbox/fake-agent.mjs`) instead of the real AI. It's
free, uses a made-up key, and deliberately leaves behind things the harness
must handle. Test entries are marked as samples, and their pull requests say
"do not merge".

## Tests

```
npm test
```
