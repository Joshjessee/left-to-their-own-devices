#!/usr/bin/env bash
# Builds the sealed box for one AI, with its CLI at the pinned version.
# Usage: bash harness/sandbox/build.sh <agent-id> [version-file]
#   version-file: where to write what the installed CLI says its version is,
#   so meta.json records the version that actually ran.
set -euo pipefail

agent="$1"
version_file="${2:-}"
here="$(cd "$(dirname "$0")" && pwd)"
cfg="$here/../../agents/${agent}.json"
field() { node -p "JSON.parse(require('fs').readFileSync(process.argv[1], 'utf8'))[process.argv[2]] ?? ''" "$cfg" "$1"; }

pkg="$(field cli_package)"
version="$(field cli_version)"
bin="$(field cli_bin)"
if [[ -z "$pkg" || -z "$version" || -z "$bin" ]]; then
  echo "::error::agents/${agent}.json needs cli_package, cli_version and cli_bin."
  exit 1
fi

docker build --quiet --pull \
  --build-arg CLI_PACKAGE="$pkg" \
  --build-arg CLI_VERSION="$version" \
  --build-arg AGENT_ID="$agent" \
  -t "ltod-agent-${agent}" "$here" > /dev/null

installed="$(timeout 60 docker run --rm "ltod-agent-${agent}" "$bin" --version 2>/dev/null | head -n 1 || true)"
if [[ -n "$version_file" ]]; then
  mkdir -p "$(dirname "$version_file")"
  printf '%s\n' "$installed" > "$version_file"
fi
echo "Built the sealed box for ${agent} with ${pkg}@${version} (the tool reports: ${installed:-no version})."
