#!/bin/sh
if [ "$*" = "api --paginate repos/oven-sh/bun/security-advisories?per_page=100" ]; then exec cat /home/patrick/work/p651b-audit/bun-advisories.json; fi
exit 1
