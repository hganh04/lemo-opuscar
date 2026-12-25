#!/bin/bash
# push.sh "<message>": commit everything of the short episodes except takes and videos, and push
cd "$(dirname "$0")/../../.."; git add -f $(find films/linh-dau -type f -not -path "*/out/*" -not -path "*/__pycache__/*" -not -name "*.mp4"); git add -u films/linh-dau; git commit -qm "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_012K9WPqHL76DRXr4LsViVdr"; git push -q origin claude/loving-franklin-dcz7ft 2>&1 | grep -v remote; git status -sb | head -1
