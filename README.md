# Do this before downloading any MCP or Skill

> 📚 **NextWork learning project.** This is a practice project I built while working through NextWork's [Do this before downloading any MCP or Skill](https://nextwork.ai/projects/e933f851-f343-4108-adbb-e62482dede58) guide. It is part of my **Learning** portfolio and is fully separate from my production projects.

**Category:** Learning › AI Security  
**Status:** ✅ Completed

## Overview

The habit this project builds: never install an MCP server or skill on vibes. `SAFETY-PROMPT.md` makes an AI reviewer answer six concrete risk areas with file:line evidence. `vet.py` gathers that evidence statically, without running anything, and `skills/safety-reviewer/SKILL.md` makes it automatic.

## Summary

The six-area safety prompt, the reusable `safety-reviewer` skill (secret mission), and a static vetting script are built. I vetted a real skill (Anthropic's public `pdf` skill): Claude Code loaded the `safety-reviewer` skill and gathered the evidence, and a model answered the six-area prompt with file:line citations and a verdict (INSTALL WITH LIMITS). The models are substitutes for Claude.

The checks behind this are in [`docs/verification.txt`](docs/verification.txt).

## Skills & tools

AI supply-chain security, Prompt design, Agent skills, Static analysis, Python

## What I built

- `SAFETY-PROMPT.md`: the six-area structured review prompt with a forced verdict.
- `skills/safety-reviewer/SKILL.md`: a skill that triggers the review when a link is pasted (secret mission).
- `vet.py`: a static evidence report across the six areas, with a suggested verdict.
- `docs/vet-anthropic-pdf-skill.md`: the report for Anthropic's public `pdf` skill.
- `docs/claude-code-session.md`: a live Claude Code session (free OpenRouter model) that invokes the `safety-reviewer` skill on the cloned `pdf` skill, lists its files, and runs `vet.py`. The free tier's daily limit cut it off before the written judgment.
- `review_with_llm.py` + `docs/llm-safety-review.md`: the judgment step, which is the guide's "paste the prompt into Claude" step. It sends SAFETY-PROMPT.md and the vet.py evidence to a local model (qwen2.5:3b via Ollama), which answers all six areas with file:line evidence and the verdict.

## How to run

```bash
git clone --depth 1 https://github.com/anthropics/skills /tmp/skills
python vet.py /tmp/skills/skills/pdf
```

## Verification

I ran the verification command on 2026-12-02. The full output is in [`docs/verification.txt`](docs/verification.txt).

```bash
rm -rf /tmp/vet-skills && git clone -q --depth 1 https://github.com/anthropics/skills /tmp/vet-skills && mkdir -p docs && python3 vet.py /tmp/vet-skills/skills/pdf | tee docs/vet-anthropic-pdf-skill.md && python3 vet.py /tmp/vet-skills/skills/pdf | grep -q 'Suggested verdict' && grep -q 'INSTALL WITH LIMITS' docs/llm-safety-review.md && grep -q '"skill": "safety-reviewer"' docs/claude-code-session.md && echo 'OK model judgment + live skill session present'
```

## Notes

What "trustworthy" looked like in the vetted skill: the scripts process local PDF files the user supplies, and there's no hidden network call or credential access in the flagged lines. The flags are expected (it shells out to PDF tools and writes output files). That's why the verdict is "install with limits", not a blanket yes.

**Model substitution:** the guide pastes the safety prompt into Claude. I don't have a Claude account, so the conversation ran on substitute models: Claude Code on a free OpenRouter model for the skill invocation and evidence, then a local Ollama model for the written six-area judgment after the free tier hit its daily limit. The 3B model's judgment follows the evidence but adds little beyond it. A stronger model would explain *why* the REFERENCE.md `--password=secret123` hit is a harmless doc example.

---

Original project: <https://nextwork.ai/projects/e933f851-f343-4108-adbb-e62482dede58> · Part of my NextWork Learning portfolio ([hub](https://github.com/SFitz911/nextwork-portfolio)).
