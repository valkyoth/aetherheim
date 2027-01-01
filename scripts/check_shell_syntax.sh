#!/usr/bin/env sh
set -eu

find scripts -type f -name '*.sh' -exec sh -c 'for script do sh -n "$script" || exit 1; done' sh {} +
