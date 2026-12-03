---
name: safety-reviewer
description: Vet an MCP server or agent skill before installing it. Triggers when the user pastes a GitHub/npm/PyPI link and asks whether it is safe, or says "vet this".
allowed-tools: Read, Bash(python3 vet.py:*), WebFetch
---
# Safety reviewer

When given a link or a local folder:
1. Fetch or clone it read-only (never install or run it).
2. Run `python3 vet.py <folder>` for the static evidence report.
3. Answer the six areas in `SAFETY-PROMPT.md` using that evidence and your own reading. Cite file:line.
4. Give the verdict line exactly as the prompt specifies.
