// Secret scrubbing. Runs on everything an AI produced (its entry, images,
// files, and the session log) before any of it leaves the machine it ran on,
// and again in the publish job before anything is committed.
//
// Two kinds of matches:
//   1. The exact value of that AI's own API key (only the agent's job knows it).
//   2. Common key shapes, for any key that might have turned up some other way.
// Text files get each match replaced with [REDACTED]. Binary files (pictures
// and the like) can't be edited safely, so a binary file with a match is
// removed instead.

import fs from "node:fs";
import path from "node:path";
import { walk } from "./files.ts";

export const REDACTED = "[REDACTED]";

/** Common API key and token shapes. Kept specific to avoid mangling normal text. */
const PATTERNS: RegExp[] = [
  /sk-ant-[A-Za-z0-9_-]{16,}/g, // Anthropic
  /sk-(?:proj|svcacct|admin)-[A-Za-z0-9_-]{20,}/g, // OpenAI (current)
  /\bsk-[A-Za-z0-9]{32,}\b/g, // OpenAI (older)
  /AIza[0-9A-Za-z_-]{35}/g, // Google
  /\bgh[pousr]_[A-Za-z0-9]{36,}\b/g, // GitHub tokens
  /\bgithub_pat_[A-Za-z0-9_]{22,}\b/g, // GitHub fine-grained tokens
  /\b(?:AKIA|ASIA)[0-9A-Z]{16}\b/g, // AWS access key IDs
  /\bxox[abprs]-[A-Za-z0-9-]{10,}\b/g, // Slack
  /\b[sr]k_live_[A-Za-z0-9]{20,}\b/g, // Stripe
  /-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----/g, // private keys
];

/** Exact secret values worth matching (ignores blanks and very short values). */
function usable(secrets: readonly string[]): string[] {
  return [...new Set(secrets.map((s) => s.trim()).filter((s) => s.length >= 8))];
}

/** Replaces every secret in a string. Returns the new text and how many were replaced. */
export function redactText(text: string, secrets: readonly string[] = []): { text: string; count: number } {
  let count = 0;
  let out = text;
  for (const secret of usable(secrets)) {
    const parts = out.split(secret);
    if (parts.length > 1) {
      count += parts.length - 1;
      out = parts.join(REDACTED);
    }
  }
  for (const re of PATTERNS) {
    out = out.replace(re, () => {
      count++;
      return REDACTED;
    });
  }
  return { text: out, count };
}

export function containsSecret(text: string, secrets: readonly string[] = []): boolean {
  return redactText(text, secrets).count > 0;
}

function isBinary(buf: Buffer): boolean {
  if (buf.subarray(0, 8192).includes(0)) return true;
  try {
    new TextDecoder("utf-8", { fatal: true }).decode(buf);
    return false;
  } catch {
    return true;
  }
}

export type Finding = { file: string; count: number; action: "replaced" | "removed" };

/**
 * Scrubs every plain file under dir, in place. Symbolic links and other
 * non-files are deleted outright (nothing we produce should contain them).
 */
export function redactDir(dir: string, secrets: readonly string[] = []): { total: number; findings: Finding[] } {
  const findings: Finding[] = [];
  let total = 0;
  const { files, skipped, truncated } = walk(dir, { skipGenerated: false });
  if (truncated) throw new Error("Too many files to scan; refusing to continue.");

  // Anything walk() refused to list (links, odd names) doesn't belong here.
  for (const s of skipped) {
    const rel = s.path.replace(/\/$/, "");
    if (rel && rel !== ".") fs.rmSync(path.join(dir, rel), { recursive: true, force: true });
  }

  for (const f of files) {
    // A file whose *name* contains a secret is removed, and its name isn't repeated.
    if (containsSecret(f.rel, secrets)) {
      fs.rmSync(f.abs, { force: true });
      findings.push({ file: "(a file whose name contained a secret)", count: 1, action: "removed" });
      total++;
      continue;
    }
    const buf = fs.readFileSync(f.abs);
    if (isBinary(buf)) {
      const n = redactText(buf.toString("latin1"), secrets).count;
      if (n > 0) {
        fs.rmSync(f.abs, { force: true });
        findings.push({ file: f.rel, count: n, action: "removed" });
        total += n;
      }
    } else {
      const { text, count } = redactText(buf.toString("utf8"), secrets);
      if (count > 0) {
        fs.writeFileSync(f.abs, text);
        findings.push({ file: f.rel, count, action: "replaced" });
        total += count;
      }
    }
  }
  return { total, findings };
}
