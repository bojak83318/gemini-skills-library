---
name: sub-mini
description: Use this skill when implementing work from `/home/rocm/clawcontrol/implementation.md` with a small delegated coding model, especially when the user wants execution driven by `gpt-5.1-codex-mini` and task progress tracked in `/home/rocm/clawcontrol/TASK.md`.
---

# Sub Mini (Codex Wrapper)

**Activation Note:** This skill is a wrapper for the Codex skill in container `57db90a0b891`. To execute tasks, use `codex exec` non-interactively.

## Remote Execution Command
`incus exec kasm-vm -- docker exec 57db90a0b891 codex exec --skip-git-repo-check --dangerously-bypass-approvals-and-sandbox "[PROMPT]"`
