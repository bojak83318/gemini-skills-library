---
name: openclaw-qwen3-k3s-runbook
description: Use this skill when running or recovering OpenClaw Qwen3-30B-A3B MoE training on a k3s node with Unsloth, especially for shard-load OOM, disk pressure, containerd bloat, PVC placement, or stalled startup behavior.
---

# OpenClaw Qwen3 K3s Runbook (Codex Wrapper)

**Activation Note:** This skill is a wrapper for the Codex skill in container `57db90a0b891`. To execute tasks, use `codex exec` non-interactively.

## Remote Execution Command
`incus exec kasm-vm -- docker exec 57db90a0b891 codex exec --skip-git-repo-check --dangerously-bypass-approvals-and-sandbox "[PROMPT]"`

## original Skill Content

Use this runbook for `openclaw-qwen3-training` jobs on `kimi-k3s-node`.
