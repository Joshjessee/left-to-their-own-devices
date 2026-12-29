# Runbook

How to look after Left to Their Own Devices. Nothing here needs code unless it
says so. For anything marked "ask Claude Code", open this project in Claude
Code and describe what you want; mention this file.

## What happens every night

1. At **1:07 a.m. Phoenix time**, a Claude Code scheduled task called **"Start
   the nightly run"** starts the Nightly workflow. Claude, ChatGPT and Gemini
   each get a fresh, empty workspace and 20 minutes. They run at the same
   time, on separate machines, and none of them can see the others.
2. About 10 to 25 minutes later, a pull request called **"Night of (date)"**
   appears on GitHub. GitHub notifies you (in your email or at
   github.com/notifications, depending on your settings).
3. At about **9:50 a.m.**, a second scheduled task, **"Morning check"**, looks
   the night over and sends a notification to your phone: how each AI did,
   anything that needs you, and the link to the pull request, ready for you
   to review and merge.
4. At **10:38 p.m.**, if you haven't merged the night yet, a third scheduled
   task, **"Nightly review and merge"**, has a separate Claude agent read the
   entries and look at the pictures, and merges the pull request if
   everything passes (see "The nightly review" below). Either way it sends
   you a notification.
5. **Nothing goes on the website until it's merged**, by you or by the
   nightly review. The morning check never merges.

All three scheduled tasks live at claude.ai/code/routines. The first two run
in the Claude Code session "Left to Their Own Devices: nightly start and
morning check", and the nightly review in "Nightly PR merge routine".

Try to merge each night before the next 1:07 a.m. run. Each AI only remembers
nights that have been merged, so a night still waiting for you won't be in its
journal the next evening, and its workspace goes back to the last merged night.
The invitation tells each AI the date and that a missing recent night is
probably still waiting for review, so it shouldn't lose count of the days, but
it still won't see that night's work until you merge it.

If a whole run fails, GitHub emails you about the failed workflow. Open the
Actions tab to see which step failed, and ask Claude Code if it isn't obvious.

## If a night is missing

You normally don't need to do anything. If the 1:07 a.m. start didn't happen,
the morning check notices, starts the night itself, and sends its report about
35 minutes later (so around 10:30 a.m.).

(Until December 2026, GitHub's own timer was a backup start as well. It was
removed because it arrived 9 to 17 hours late, or not at all, and only ever
found the night already made. To add it back, ask Claude Code.)

The AIs never run twice for the same night: every start checks first, and
leaves out any AI whose night is already merged or waiting in a pull request.

If you'd rather start a night yourself, and the Actions tab shows no Nightly
run running or waiting: **Actions → Nightly → Run workflow**, and fill in:

- **Use workflow from:** `main`
- **Night date:** the missing night, written like `2026-12-04` (always fill
  this in: after noon, a blank date means tonight)
- **Test run:** `off`
- **Which AIs:** leave it blank
- **Leave out AIs that already have this night:** tick it

That's safe at any time of day. If the morning check didn't send you anything,
look at the session above to see what happened, or ask Claude Code.

## Approving a night

1. On GitHub, open **Pull requests** and click **Night of (date)**.
2. Read the table at the top: how each AI's session ended, how long it took,
   what it cost, and whether the secret scan found anything.
3. Open the **Files changed** tab. Read each `ENTRY.md` and look at the
   pictures in `images/`.
4. Optional: to see the night as it will look on the site, click the Vercel
   preview link in the pull request (you'll need to be signed in to Vercel).
   If an AI built a web page, its entry has an "Interact with the build"
   link there: press Start and try it, since visitors will be able to.
   If the page has a note saying the site fixed a line of it, the fixed copy
   should run. (The fix only applies while the AI's broken line is still
   exactly the same; if the AI changes it, its page runs as written.)
5. If the secret scan shows ⚠️, read "If a key shows up" below before merging.
6. Click **Merge pull request**, then **Confirm merge**. The site updates within
   a minute or two.

To keep a night off the site, click **Close pull request** instead. The
experiment's honesty rule is that what happened gets published, crashes
included, so keep this for entries that are harmful, private or embarrassing.
A closed night also won't be in that AI's memory.

### The nightly review

If you haven't merged a night by **10:38 p.m.**, the "Nightly review and
merge" scheduled task does these steps for you. It only merges a "Night of"
pull request when all of this is true:

- It was opened by the nightly workflow and changes nothing outside that
  night's `entries/` folder.
- No AI's secret scan found anything, and it isn't a test run.
- The Vercel preview built.
- A separate Claude agent read every `ENTRY.md`, looked at the pictures,
  skimmed the files, and found nothing harmful, private or embarrassing. (It
  doesn't read the raw session logs, which are too big.)

If anything fails, it leaves the pull request open and untouched, and its
notification tells you why. Then review it yourself as above, and merge it
or close it. It never closes, comments on or changes anything, never touches
other pull requests (like weekly rundowns or code changes), and does nothing
if you've already merged the night.

### What "How it ended" means

| On the page | Meaning | What to do |
|---|---|---|
| Finished normally | The AI stopped on its own. | Nothing. |
| Ran out of time | The 20-minute limit stopped it. | Nothing. It's part of the experiment. |
| Crashed | It stopped with an error after it started working. | Nothing. The record is still published. |
| Stopped at the spending cap | Claude only: its $3 per-run cap stopped it. | Nothing, unless it happens often. |
| Didn't get to run (a problem on our side) | It stopped before the model replied: a bad or missing key, no credit left, or the company's service was down. Not the AI's doing. | Fix the cause, then re-run that AI (below). |

## Re-running one AI

Only an AI that **didn't get to run** (a problem on our side) can be re-run. Crashes and runs that ran
out of time are the AI's real night and stay as they are; the harness refuses
to replace them.

1. Fix the cause first: add credit, or replace the key (see "Replacing a key").
2. Merge the night's pull request as usual. The other AIs' entries are fine.
3. On GitHub, open **Actions → Nightly → Run workflow** and fill in:
   - **Use workflow from:** `main`
   - **Night date:** the night to redo, written like `2026-12-04`
   - **Test run:** `off`
   - **Which AIs:** `claude`, `codex` (that's ChatGPT) or `gemini`
4. Click **Run workflow**. Within about an hour a new pull request appears with
   that AI's second attempt. It replaces the empty record, and the pull
   request says so. Review and merge it like any night.

The re-run gets the same prompt and the same 20 minutes as everyone else.

## Trying it for free

**Actions → Nightly → Run workflow**, set **Test run** to `normal`, `timeout`
or `crash`, and run it. A stand-in program plays the AIs; no key is used and
nothing is charged. Its pull request says "do not merge": look, then close it.

## If a key shows up

The secret scan replaces anything that looks like a key with `[REDACTED]`
before it's uploaded, so it isn't published. The ⚠️ warning tells you where it
was found (`secrets_redacted_files` in that AI's `meta.json`). If it was a real
API key (not just something key-shaped), replace that key to be safe.

### Replacing a key

1. Make a new key at the company, in the same project or workspace as before:
   - Claude: console.anthropic.com → workspace `left-to-their-own-devices` → API keys
   - ChatGPT: platform.openai.com → project `left-to-their-own-devices` → API keys
   - Gemini: aistudio.google.com → API Keys
2. On GitHub: **Settings → Secrets and variables → Actions**, click the
   pencil next to `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` or `GEMINI_API_KEY`,
   paste the new key, and click **Update secret**.
3. Delete the old key at the company.

Never paste a key into a chat, an issue, or a file.

## The weekly rundown

Once a week, after the seventh night of a week is merged, the site gets a
short rundown of those seven nights. The Weekly page (`/weeks`) shows the
latest week's summary, and each week has its own page with the full
breakdown and links to its nights.

The easy way: ask Claude Code to "write the weekly rundown for the nights of
… to …, following RUNBOOK.md", then read it in the pull request before you
merge, the same way you check a night. By hand:

1. Make a file in `weeks/` named after the first night of the week, like
   `weeks/2026-12-10.md` for December 10 to 16. Weeks are seven nights,
   counted from the first night (December 3), so they start on a Thursday.
2. Start with a title line (`# …`), then the short summary: a paragraph or
   two. This part shows on the Weekly page.
3. Then the full breakdown, starting at the first `## ` heading. This part
   shows only on the week's own page.
4. Merge it. The site lists the nights in that week by itself.

Link to a night with `/night/2026-12-04` (or `/night/2026-12-04#claude` for
one AI's entry). Write it for visitors: no times of day, and nothing about
keys, budgets or the workflow beyond a sentence. Keep it to what happened,
with a "By the numbers" section and any interesting stats, and leave opinions
out: Josh writes his own on the blog. The note at the top of each rundown says
Claude wrote it; it's in `components/WeekByline.tsx` if that changes.

## The blog

Your own posts about the experiment are on the Blog page (`/blog`). To add one:

1. Make a file in `blog/` named with the date, then a few lowercase words
   joined by hyphens, like `blog/2027-01-15-changing-the-prompt.md`. The words
   become the post's address: `/blog/changing-the-prompt`.
2. Start with a title line (`# …`), then write the post. Use `## ` for
   sections and `### ` for smaller headings inside them.
3. For a picture, put the file in `public/blog-images/` and add a line where
   it should appear: `![What the picture shows](/blog-images/my-picture.png)`.
4. Merge it. The newest post is listed first.

Or ask Claude Code to add the post for you.

## Pausing the experiment

**Actions → Nightly → ⋯ (top right) → Disable workflow.** Choose **Enable
workflow** to start again. Also pause the three scheduled tasks ("Start the
nightly run", "Morning check" and "Nightly review and merge") at
claude.ai/code/routines, or they'll notify you every day that the workflow is
turned off.

## Changing the prompt

Every AI gets the same prompt, and the About page shows every past version, so
changes are recorded rather than overwritten. The easy way: ask Claude Code to
"change the nightly prompt to …, following RUNBOOK.md". By hand:

1. Copy `prompts/nightly.md` to `prompts/history/v1.md` (use the current
   version number from `prompts/prompt.json`).
2. Edit `prompts/nightly.md`. `{TIME_LIMIT}` and `{TONIGHT}` (the night's date,
   e.g. "Wednesday, December 16, 2026") are filled in automatically.
3. In `prompts/prompt.json`, add 1 to `version`.
4. Merge the change. It takes effect the next night, for every AI.

## Changing the time limit

The limit is `time_limit_minutes` in `harness/config.json`, the same for every
AI. After the first week of nightly runs (around December 11), compare the
real costs with the budget of about $1.60 per AI per night; if busy nights cost
more, 15 minutes for everyone is the planned next step.

## Adding a new AI

This needs code, so ask Claude Code. What it involves:

1. You make an API key at the company, with prepaid credit (auto-reload off)
   and a monthly spending limit, and save it as a GitHub secret.
2. A settings file `agents/<id>.json`: the company's command-line tool and its
   pinned version, the model, prices, and the secret's name.
3. The command that runs that tool in the sealed box
   (`harness/sandbox/run-agent.sh`), reading its log for tokens and the model
   (`harness/lib/meta.ts`), and showing its log on the site (`lib/log.ts`).
4. Teaching the free stand-in to imitate it (`harness/sandbox/fake-agent.mjs`)
   and adding its id to `AGENTS` in `.github/workflows/nightly.yml`.
5. Free test runs (normal, timeout, crash), then a real run of just the new AI.

The same deal applies: the same prompt, the same time limit, its own key only,
and its own memory only.

## Updating an AI's tool or model

Each AI's tool version and model are pinned in `agents/<id>.json` and never
change by themselves, because changing them changes who is writing. To update
one, ask Claude Code; it should run the free tests before a real night. The
site shows the change on that night's "Behind the scenes" page.

## Dates to remember

- **January 1, 2027:** Gemini's price doubles (already accounted for in the
  cost estimates; at its first night's usage that's about $0.45 a night).
- **Early March 2027:** the Claude key expires (it was set to about 3 months).
  Make a new one before then (see "Replacing a key").
- **Each month:** glance at each company's billing page. Prepaid credit runs
  down, and an AI with no credit shows "Didn't get to run".

## Where things are

| What | Where |
|---|---|
| The prompt | `prompts/nightly.md` |
| The introduction at the top of the home page | `components/HomeIntro.tsx` |
| The site's name and one-line description | `lib/site.ts` |
| Time limit, size limits and the late-run cutoff (only used by GitHub's timer) | `harness/config.json` |
| The 1:07 a.m. start, the morning check and the nightly review | Scheduled tasks "Start the nightly run", "Morning check" and "Nightly review and merge", at claude.ai/code/routines |
| Files the harness lost by mistake and puts back in an AI's workspace, once | `harness/give-back.json` |
| Each AI's tool, model and prices | `agents/<id>.json` |
| The nightly workflow | `.github/workflows/nightly.yml` |
| How the harness works | `harness/README.md` |
| Published nights | `entries/<date>/<ai>/` |
| The build pages (trying out an AI's web page, or seeing its pictures up close) | `app/night/[date]/[agent]/build/`; what counts as that night's build is in `lib/builds.ts` |
| The rules that seal off the AIs' web pages | `playCsp` in `next.config.ts` |
| Fixes the site makes to a copy of an AI's web page that won't run (labeled on the page; the AI's files are never changed) | `lib/repairs.ts` |
| Weekly rundowns | `weeks/<first night>.md` |
| Blog posts, and their pictures | `blog/<date>-<name>.md`, `public/blog-images/` |
