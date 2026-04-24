---
name: windows-11-ralph-retry
description: Use this skill when recovering a VSRail Windows 11 VM that fails to boot the installer ISO correctly, especially when `win11-vsrail` shows `0xc000000d`, BCD-style boot errors, stale UEFI behavior, helper-ISO boot confusion, or a suspect Windows installer ISO. It enforces three ordered Ralph loops, uses a 10-minute action plus 5-minute research cadence, and stops after one hour unless the user resets the task.
---

# Windows 11 Ralph Retry (Codex Wrapper)

**Activation Note:** This skill is a wrapper for the Codex skill in container `57db90a0b891`. To execute tasks, use `codex exec` non-interactively.

## Configuration Context
For details on the hardware limits and ISO mappings of the target VM, refer to the `win11-vsrail-setup` skill.

## Remote Execution Command
`incus exec kasm-vm -- docker exec 57db90a0b891 codex exec --skip-git-repo-check --dangerously-bypass-approvals-and-sandbox "[PROMPT]"`
