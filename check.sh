#!/usr/bin/env bash
# Run in a complete clone with tags and all three submodules initialized.
set -euo pipefail
cd "$(dirname "$0")"

# A detached but clean checkout at the wrong revision is still invalid.
test "$(git rev-parse HEAD:engine)" = "$(git -C engine rev-parse HEAD)" || { echo "Wrong engine checkout" >&2; exit 1; }
test "$(git rev-parse HEAD:server)" = "$(git -C server rev-parse HEAD)" || { echo "Wrong server checkout" >&2; exit 1; }
test "$(git rev-parse HEAD:mobile)" = "$(git -C mobile rev-parse HEAD)" || { echo "Wrong mobile checkout" >&2; exit 1; }
cmp -s mobile/engine.rev server/engine.rev || { echo "Different engine pins" >&2; exit 1; }
tag=$(cat mobile/engine.rev)
[[ "$tag" =~ ^v[0-9]+\.[0-9]+\.[0-9]+(\+[1-9][0-9]*)?$ ]] || { echo "Invalid engine tag" >&2; exit 1; }
revision=$(git -C engine rev-parse --verify "refs/tags/$tag^{commit}") || { echo "Missing engine tag" >&2; exit 1; }
test "$revision" = "$(git rev-parse HEAD:engine)" || { echo "Engine tag and submodule differ" >&2; exit 1; }
mobile_tag="v$(sed -n 's/^version: //p' mobile/pubspec.yaml)"
server_tag="v$(cat server/VERSION)"
[[ "$mobile_tag" =~ ^v[0-9]+\.[0-9]+\.[0-9]+\+[1-9][0-9]*$ ]] || { echo "Invalid mobile version" >&2; exit 1; }
[[ "$server_tag" =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ ]] || { echo "Invalid server version" >&2; exit 1; }
mobile_commit=$(git -C mobile rev-parse --verify "refs/tags/$mobile_tag^{commit}") || { echo "Missing mobile tag" >&2; exit 1; }
server_commit=$(git -C server rev-parse --verify "refs/tags/$server_tag^{commit}") || { echo "Missing server tag" >&2; exit 1; }
test "$mobile_commit" = "$(git rev-parse HEAD:mobile)" || { echo "Mobile tag and submodule differ" >&2; exit 1; }
test "$server_commit" = "$(git rev-parse HEAD:server)" || { echo "Server tag and submodule differ" >&2; exit 1; }
dirty=$(git -C engine status --porcelain --untracked-files=normal)
test -z "$dirty" || { echo "Modified engine sources" >&2; exit 1; }
dirty=$(git -C mobile status --porcelain --untracked-files=normal)
test -z "$dirty" || { echo "Modified mobile sources" >&2; exit 1; }
dirty=$(git -C server status --porcelain --untracked-files=normal)
test -z "$dirty" || { echo "Modified server sources" >&2; exit 1; }
"${PYTHON:-python3}" -B mobile/tool/build_local.py --check-only --tag "$mobile_tag"
printf 'Verified engine %s (%s) and Flutter bridge.\n' "$tag" "$revision"
