#!/usr/bin/env bash
# Builds the sealed box for one AI, with its CLI at the pinned version.
# Usage: bash harness/sandbox/build.sh <agent-id>
set -euo pipefail

agent="$1"
here="$(cd "$(dirname "$0")" && pwd)"
cfg="$here/../../agents/${agent}.json"
field() { node -p "JSON.parse(require('fs').readFileSync(process.argv[1], 'utf8'))[process.argv[2]] ?? ''" "$cfg" "$1"; }

pkg="$(field cli_package)"
version="$(field cli_version)"
if [[ -z "$pkg" || -z "$version" ]]; then
  echo "::error::agents/${agent}.json needs cli_package and cli_version."
  exit 1
fi

docker build --quiet --pull \
  --build-arg CLI_PACKAGE="$pkg" \
  --build-arg CLI_VERSION="$version" \
  -t "ltod-agent-${agent}" "$here" > /dev/null
echo "Built the sealed box for ${agent} with ${pkg}@${version}."
