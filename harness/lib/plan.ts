// Decides which AIs a run should start, so that no AI ever gets the same
// night twice.
//
// An AI already has a night when its entry is on main (merged), or when a run
// has already made it and it's sitting in a branch named night/<date>-run<N>
// (its pull request is waiting for Josh, or he closed it). The workflow is
// scheduled several times a night in case GitHub starts a run late or skips
// it, so the later runs depend on this to see that an earlier one already did
// the work.

import fs from "node:fs";
import path from "node:path";
import { isValidAgentId, isValidDate, neverGotToWork } from "./files.ts";
import type { AgentConfig } from "./meta.ts";

/** Reads branches on GitHub. Only ever reads. */
export type BranchReader = {
  /** Names (without refs/heads/) of the branches that start with `prefix`. */
  branches(prefix: string): Promise<string[]>;
  /** The folder names directly under entries/<night>/ on that branch. */
  foldersIn(branch: string, night: string): Promise<string[]>;
};

/**
 * For each AI with an entry for `night` in a night/<night>-run<N> branch, the
 * name of that branch (the earliest run, if there are several). Branches whose
 * pull request was merged are found too; main already has those entries.
 */
export async function nightInBranches(night: string, reader: BranchReader): Promise<Map<string, string>> {
  if (!isValidDate(night)) throw new Error(`Not a valid date: ${night}`);
  const prefix = `night/${night}-run`;
  const runNumber = (b: string) => Number(b.slice(prefix.length)) || 0;
  const branches = (await reader.branches(prefix)).filter((b) => b.startsWith(prefix));
  branches.sort((a, b) => runNumber(a) - runNumber(b));
  const found = new Map<string, string>();
  for (const branch of branches) {
    for (const agent of await reader.foldersIn(branch, night)) {
      if (isValidAgentId(agent) && !found.has(agent)) found.set(agent, branch);
    }
  }
  return found;
}

/**
 * Reads branches through GitHub's REST API with the workflow's own token
 * (which only needs to read the repository's contents). Retries a couple of
 * times, because a wrong answer here could mean running the AIs twice.
 */
export function githubBranchReader(opts: {
  repo: string;
  token: string;
  apiUrl?: string;
  fetchFn?: typeof fetch;
  retryDelayMs?: number;
}): BranchReader {
  if (!/^[\w.-]+\/[\w.-]+$/.test(opts.repo)) throw new Error(`Not a repository name: ${opts.repo}`);
  if (!opts.token) throw new Error("A GitHub token is needed to look for nights waiting in a pull request.");
  const api = (opts.apiUrl ?? "https://api.github.com").replace(/\/+$/, "");
  const fetchFn = opts.fetchFn ?? fetch;
  const retryDelayMs = opts.retryDelayMs ?? 3000;

  /** The parsed JSON answer, or null for "not found". */
  async function get(pathAndQuery: string): Promise<unknown> {
    let last = "";
    for (let attempt = 1; attempt <= 3; attempt++) {
      if (attempt > 1) await new Promise((r) => setTimeout(r, retryDelayMs));
      try {
        const res = await fetchFn(`${api}/repos/${opts.repo}/${pathAndQuery}`, {
          headers: {
            Accept: "application/vnd.github+json",
            Authorization: `Bearer ${opts.token}`,
            "User-Agent": "left-to-their-own-devices-harness",
            "X-GitHub-Api-Version": "2022-11-28",
          },
        });
        if (res.status === 404) return null;
        if (res.ok) return await res.json();
        last = `GitHub answered ${res.status}`;
        // Retrying won't change these answers.
        if (res.status === 401 || res.status === 403 || res.status === 422) break;
      } catch (err) {
        last = err instanceof Error ? err.message : String(err);
      }
    }
    throw new Error(`Couldn't check GitHub for nights waiting in a pull request (${last}).`);
  }

  return {
    async branches(prefix) {
      const refs = await get(`git/matching-refs/heads/${prefix}`);
      if (refs === null) return [];
      if (!Array.isArray(refs)) throw new Error("Unexpected answer from GitHub when listing branches.");
      return refs
        .map((r) => (typeof r?.ref === "string" ? r.ref : ""))
        .filter((ref) => ref.startsWith("refs/heads/"))
        .map((ref) => ref.slice("refs/heads/".length));
    },
    async foldersIn(branch, night) {
      if (!isValidDate(night)) throw new Error(`Not a valid date: ${night}`);
      const items = await get(`contents/entries/${night}?ref=${encodeURIComponent(branch)}`);
      if (items === null) return [];
      if (!Array.isArray(items)) return [];
      return items.filter((i) => i?.type === "dir" && typeof i.name === "string").map((i) => i.name as string);
    },
  };
}

export type Plan = {
  /** The AIs to run, in the order given. */
  run: AgentConfig[];
  /** Short lines for the log: who was left out or will be replaced, and why. */
  notes: string[];
};

/**
 * Which of `agents` should run for `night`.
 *
 * - Nothing yet: it runs.
 * - Scheduled runs (`skipExisting`): an AI that already has the night, merged
 *   or in a branch, is left out.
 * - Runs started by hand: an entry on main may be replaced only if it records
 *   a run that never got to work. Anything else that exists stops the run with
 *   a message saying what to do, so nothing is redone by accident.
 */
export function planNight(opts: {
  agents: AgentConfig[];
  night: string;
  entriesDir: string;
  inBranches: Map<string, string>;
  skipExisting: boolean;
}): Plan {
  const { night } = opts;
  const run: AgentConfig[] = [];
  const notes: string[] = [];
  for (const a of opts.agents) {
    const onMain = path.join(opts.entriesDir, night, a.id);
    const merged = fs.existsSync(onMain);
    const branch = opts.inBranches.get(a.id);
    if (!merged && !branch) {
      run.push(a);
    } else if (opts.skipExisting) {
      notes.push(
        merged
          ? `Skipping ${a.id}: entries/${night}/${a.id} already exists.`
          : `Skipping ${a.id}: the night of ${night} is already in the branch ${branch}, waiting in a pull request (or its pull request was closed).`,
      );
    } else if (merged) {
      // Main decides. (A merged night's branch is still there and holds the
      // same entry, so it's ignored here.)
      if (!neverGotToWork(onMain)) {
        throw new Error(
          `entries/${night}/${a.id} already exists. Choose a different night, or leave that AI out of "Which AIs". ` +
            `(Only a run that never got to work can be redone.)`,
        );
      }
      // Nothing the AI did is lost: that record holds no work of its own.
      notes.push(`Re-running ${a.id}: its earlier run for ${night} never got to work, so it will be replaced.`);
      run.push(a);
    } else {
      throw new Error(
        `${a.id} already has the night of ${night}: it's in the branch ${branch}, waiting in a pull request ` +
          `(or its pull request was closed). Merge that pull request first, or leave that AI out of "Which AIs". ` +
          `If its pull request was closed on purpose and this AI should have the night again, delete that branch first.`,
      );
    }
  }
  return { run, notes };
}
