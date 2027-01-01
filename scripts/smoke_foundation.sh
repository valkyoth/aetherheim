#!/usr/bin/env sh
set -eu

run_aetherheim() {
    cargo run --quiet --locked -p aetherheim -- "$@"
}

expected_version="$(python3 scripts/workspace_version.py)"
test -n "$expected_version"

help_output="$(run_aetherheim help)"
printf '%s\n' "$help_output" | grep -F -q -x "Aetherheim $expected_version"
printf '%s\n' "$help_output" | grep -q '^USAGE:$'
test "$(run_aetherheim)" = "$help_output"
test "$(run_aetherheim -h)" = "$help_output"
test "$(run_aetherheim --help)" = "$help_output"

version_output="$(run_aetherheim --version)"
test "$version_output" = "aetherheim $expected_version"
test "$(run_aetherheim -V)" = "$version_output"

doctor_output="$(run_aetherheim doctor)"
printf '%s\n' "$doctor_output" | grep -F -q -x "version=$expected_version"
printf '%s\n' "$doctor_output" | grep -q '^publishing=disabled$'
printf '%s\n' "$doctor_output" | grep -q '^status=foundation-only$'

set +e
unknown_output="$(run_aetherheim definitely-not-a-command 2>&1)"
unknown_status=$?
set -e
test "$unknown_status" -eq 2
test "$unknown_output" = "unknown command"

set +e
extra_output="$(run_aetherheim doctor extra 2>&1)"
extra_status=$?
set -e
test "$extra_status" -eq 2
test "$extra_output" = "unexpected arguments"

echo "foundation black-box smoke passed"
