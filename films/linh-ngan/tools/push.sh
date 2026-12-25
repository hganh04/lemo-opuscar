#!/bin/bash
# push.sh "<message>": commit everything of the short episodes except takes and videos, and push
cd "$(dirname "$0")/../../.."; git add -f $(find films/linh-ngan -type f -not -path "*/out/*" -not -path "*/__pycache__/*" -not -name "*.mp4"); git add -u films/linh-ngan; git commit -qm "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_012K9WPrQ2D8By4Y5nYsiWSF"; git push -q origin claude/linh-tap-ngan 2>&1 | grep -v remote; git status -sb | head -1
