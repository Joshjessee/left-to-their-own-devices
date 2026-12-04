#!/usr/bin/env bash
# Runs one AI inside its sealed box, with a hard time limit.
#
# Usage: bash harness/sandbox/run-agent.sh <agent-id> <workspace> <state-dir> <time-limit-seconds> <budget-usd> <mode>
#   mode: "real", or "test-normal" | "test-timeout" | "test-crash" for the stand-in AI.
#
# The agent's own API key must be in this step's environment as AGENT_KEY.
# It goes into the box under the name its CLI expects (agents/<id>.json
# "key_env"), passed by name so its value never appears on a command line.
#
# Writes, outside the workspace (so the AI can't touch them):
#   <state>/log.jsonl     everything the CLI printed (its session log)
#   <state>/stderr.txt    its error output
#   <state>/run.json      start and end times and the exit code
#   <state>/agent-home/   for Codex: its session record, used only for token counts
# Prints nothing the AI wrote: Actions logs on a public repo are public.
set -euo pipefail

agent="$1"; workspace="$2"; state="$3"; limit="$4"; budget="$5"; mode="$6"
here="$(cd "$(dirname "$0")" && pwd)"
cfg="$here/../../agents/${agent}.json"
field() { node -p "JSON.parse(require('fs').readFileSync(process.argv[1], 'utf8'))[process.argv[2]] ?? ''" "$cfg" "$1"; }

[[ "$limit" =~ ^[0-9]+$ ]] || { echo "::error::Bad time limit"; exit 1; }
[[ "$budget" =~ ^[0-9]+(\.[0-9]+)?$ ]] || { echo "::error::Bad budget"; exit 1; }

key_env="$(field key_env)"
secret_name="$(field secret_name)"
model="$(field model_id)"
export_dir="$(field export_home_dir)"
[[ "$key_env" =~ ^[A-Z][A-Z0-9_]*$ ]] || { echo "::error::agents/${agent}.json needs key_env"; exit 1; }

case "$mode" in
  real)
    case "$agent" in
      claude)
        cmd=(claude -p --output-format stream-json --verbose --model "$model"
             --dangerously-skip-permissions --max-budget-usd "$budget" --no-session-persistence)
        ;;
      codex)
        # "-" reads the prompt from stdin. Settings: homes/codex/.codex/config.toml.
        cmd=(codex exec --json --skip-git-repo-check --dangerously-bypass-approvals-and-sandbox
             --model "$model" -)
        ;;
      gemini)
        # The prompt arrives on stdin. Settings: homes/gemini/.gemini/settings.json.
        cmd=(gemini --output-format stream-json --model "$model" --approval-mode yolo --skip-trust)
        ;;
      *) echo "::error::No run command for ${agent}."; exit 1 ;;
    esac
    ;;
  test-normal|test-timeout|test-crash)
    cmd=(node /opt/harness/fake-agent.mjs "${mode#test-}" "$agent")
    ;;
  *) echo "::error::Unknown mode: ${mode}"; exit 1 ;;
esac

if [[ -z "${AGENT_KEY:-}" ]]; then
  echo "::error::The ${secret_name} secret isn't set for this repository."
  exit 1
fi
export "${key_env}=${AGENT_KEY}"
unset AGENT_KEY

# The box must not be able to ask the cloud machine about itself.
sudo iptables -I DOCKER-USER -d 169.254.169.254 -j REJECT 2>/dev/null \
  || echo "::warning::Couldn't block the cloud metadata address."

# The box runs as user 1000; let it write its workspace.
sudo chown -R 1000:1000 "$workspace"
mkdir -p "$state"

box="agent-${agent}"
started="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
set +e
# Inner timeout: at the limit, interrupt the CLI (like pressing Ctrl-C) so it
# can wrap up, then force it to stop 60 seconds later. Outer timeout: a
# backstop in case the box itself hangs.
timeout --kill-after=30 $((limit + 300)) \
  docker run -i --init --name "$box" \
    --memory 12g --memory-swap 12g --pids-limit 8192 --shm-size 1g \
    -v "${workspace}:/workspace" -w /workspace \
    -e "$key_env" \
    "ltod-agent-${agent}" \
    timeout --signal=INT --kill-after=60 "$limit" "${cmd[@]}" \
  < "$state/prompt.txt" > "$state/log.jsonl" 2> "$state/stderr.txt"
code=$?
set -e
ended="$(date -u +%Y-%m-%dT%H:%M:%SZ)"

docker kill "$box" > /dev/null 2>&1 || true

# Codex reports its token counts only when it finishes on its own. Its session
# record (in the box's home folder) keeps running totals, so copy that out to
# know the cost of a run the time limit stopped. `docker cp` copies shortcuts
# as shortcuts, never what they point to.
if [[ -n "$export_dir" && "$export_dir" =~ ^[A-Za-z0-9._/-]+$ && "$export_dir" != *..* ]]; then
  mkdir -p "$state/agent-home"
  if timeout 120 docker cp "${box}:/home/node/${export_dir}" "$state/agent-home/" > /dev/null 2>&1; then
    size_kb="$(du -sk "$state/agent-home" | cut -f1)"
    if (( size_kb > 300 * 1024 )); then
      echo "::warning::The session record was too big to read (${size_kb} KB); leaving it out."
      rm -rf "$state/agent-home"
    fi
  fi
fi
docker rm -f "$box" > /dev/null 2>&1 || true

sudo chown -R "$(id -u):$(id -g)" "$workspace"
printf '{"started_at":"%s","ended_at":"%s","exit_code":%d}\n' "$started" "$ended" "$code" > "$state/run.json"
echo "The ${agent} session ended with exit code ${code}."
