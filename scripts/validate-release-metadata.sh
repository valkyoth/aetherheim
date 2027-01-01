#!/usr/bin/env sh
set -eu

manifest_version="$(python3 scripts/workspace_version.py)"
version="${1:-$manifest_version}"
if [ "$manifest_version" != "$version" ]; then
    echo "workspace version ${manifest_version} does not match ${version}" >&2
    exit 1
fi

notes="release-notes/RELEASE_NOTES_${version}.md"
test -s "$notes"
scripts/check_dependency_policy.py
test -s LICENSE
test -s SECURITY.md
test -s docs/RELEASE_PLAN.md
