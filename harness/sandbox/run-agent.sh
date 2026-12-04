#!/usr/bin/env bash
# Runs one AI inside its sealed box, with a hard time limit.
#
# Usage: bash harness/sandbox/run-agent.sh <agent-id> <workspace> <state-dir> <time-limit-seconds> <budget-usd> <mode>
#   mode: "real", or "test-normal" | "test-timeout" | "test-crash" for the stand-in AI.
#
# The agent's own API key must already be in this step's environment (for
# Claude: ANTHROPIC_API_KEY). It is passed into the box by name, so its value
# never appears on a command line.
#
# Writes, outside the workspace (so the AI can't touch them):
#   <state>/log.jsonl   everything the CLI printed (its session log)
#   <state>/stderr.txt  its error output
#   <state>/run.json    start and end times and the exit code
# Prints nothing the AI wrote: Actions logs on a public repo are public.
set -euo pipefail

agent="$1"; workspace="$2"; state="$3"; limit="$4"; budget="$5"; mode="$6"
here="$(cd "$(dirname "$0")" && pwd)"
cfg="$here/../../agents/${agent}.json"
field() { node -p "JSON.parse(require('fs').readFileSync(process.argv[1], 'utf8'))[process.argv[2]] ?? ''" "$cfg" "$1"; }

[[ "$limit" =~ ^[0-9]+$ ]] || { echo "::error::Bad time limit"; exit 1; }
[[ "$budget" =~ ^[0-9]+(\.[0-9]+)?$ ]] || { echo "::error::Bad budget"; exit 1; }

key_var="$(field secret_name)"
model="$(field model_id)"

case "$mode" in
  real)
    case "$agent" in
      claude)
        cmd=(claude -p --output-format stream-json --verbose --model "$model"
             --dangerously-skip-permissions --max-budget-usd "$budget" --no-session-persistence)
        ;;
      *) echo "::error::No run command for ${agent} yet."; exit 1 ;;
    esac
    ;;
  test-normal|test-timeout|test-crash)
    cmd=(node /opt/harness/fake-agent.mjs "${mode#test-}")
    ;;
  *) echo "::error::Unknown mode: ${mode}"; exit 1 ;;
esac

if [[ -z "${!key_var:-}" ]]; then
  echo "::error::The ${key_var} secret isn't set for this repository."
  exit 1
fi

# The box must not be able to ask the cloud machine about itself.
sudo iptables -I DOCKER-USER -d 169.254.169.254 -j REJECT 2>/dev/null \
  || echo "::warning::Couldn't block the cloud metadata address."

# The box runs as user 1000; let it write its workspace.
sudo chown -R 1000:1000 "$workspace"
mkdir -p "$state"

started="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
set +e
# Inner timeout: at the limit, interrupt the CLI (like pressing Ctrl-C) so it
# can wrap up, then force it to stop 60 seconds later. Outer timeout: a
# backstop in case the box itself hangs.
timeout --kill-after=30 $((limit + 300)) \
  docker run --rm -i --init --name "agent-${agent}" \
    --memory 12g --memory-swap 12g --pids-limit 8192 --shm-size 1g \
    -v "${workspace}:/workspace" -w /workspace \
    -e "$key_var" \
    "ltod-agent-${agent}" \
    timeout --signal=INT --kill-after=60 "$limit" "${cmd[@]}" \
  < "$state/prompt.txt" > "$state/log.jsonl" 2> "$state/stderr.txt"
code=$?
set -e
ended="$(date -u +%Y-%m-%dT%H:%M:%SZ)"

docker kill "agent-${agent}" > /dev/null 2>&1 || true
sudo chown -R "$(id -u):$(id -g)" "$workspace"
printf '{"started_at":"%s","ended_at":"%s","exit_code":%d}\n' "$started" "$ended" "$code" > "$state/run.json"
echo "The ${agent} session ended with exit code ${code}."
