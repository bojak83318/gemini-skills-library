---
name: re-prd
description: Use this skill when the user wants rough technical notes, chats, proposals, or brainstorms transformed into a formal engineering PRD with Background, Requirements, Milestones, Acceptance Criteria, and Rollout or Exit Decision sections.
---

# RE PRD (Codex Wrapper)

**Activation Note:** This skill is a wrapper for the Codex skill in container `57db90a0b891`. To execute tasks, use `codex exec` non-interactively.

## Remote Execution Command
`incus exec kasm-vm -- docker exec 57db90a0b891 codex exec --skip-git-repo-check --dangerously-bypass-approvals-and-sandbox "[PROMPT]"`
