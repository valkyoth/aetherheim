#!/usr/bin/env sh
set -eu

mode="${1:-check}"
if [ "$mode" != "check" ]; then
    echo "usage: scripts/validate-modularity-policy.sh check" >&2
    exit 2
fi

violations="$(find crates scripts -type f \( -name '*.rs' -o -name '*.py' -o -name '*.rb' -o -name '*.sh' \) \
    -exec awk 'FNR == 501 { print FILENAME }' {} +)"
if [ -n "$violations" ]; then
    echo "Code files exceed 500 lines:" >&2
    echo "$violations" >&2
    exit 1
fi

for crate in aetherheim aetherheim-bounds aetherheim-config aetherheim-core aetherheim-ids aetherheim-proof-core aetherheim-testkit; do
    test -f "crates/${crate}/Cargo.toml"
done

test ! -d src
