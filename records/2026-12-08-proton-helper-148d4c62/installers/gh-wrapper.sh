#!/bin/sh
# Exact-argument stand-in for the Bun advisory query only (#592 / #2378 P6 installer audit); snapshot fetched on the workstation.
if [ "$*" = "api --paginate repos/oven-sh/bun/security-advisories?per_page=100" ]; then exec cat "$HOME/work/tmp/p148d-audit/bun-advisories.json"; fi
echo "p148d gh wrapper: refusing $*" >&2; exit 1
