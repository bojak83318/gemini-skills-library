---
name: main-loop
description: Use this skill for PRD-driven execution loops where one main agent orchestrates bounded sub-agents, keeps trying viable paths, logs what worked and what failed, and stops only when the PRD acceptance criteria pass or all PRD paths are exhausted.
---

# Main Loop (Codex Wrapper)

**Activation Note:** This skill is a wrapper for the Codex skill in container `57db90a0b891`. To execute tasks, use `codex exec` non-interactively.

## Remote Execution Command
`incus exec kasm-vm -- docker exec 57db90a0b891 codex exec --skip-git-repo-check --dangerously-bypass-approvals-and-sandbox "[PROMPT]"`

## original Skill Content

Use this skill when the task is a long-running implementation or recovery workflow that must be driven by a PRD, not by ad hoc stopping points.
