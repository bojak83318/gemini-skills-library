---
name: proxima-verification
description: Re-run OWASP-based security verification for Proxima-Secure-Remediated versus Zen4-bit/Proxima after repo revisions. Use when Codex needs to compare the current remediated repo to upstream, reconstruct or refresh Proxima findings, update a PRD or verification report in Research/, or produce diff-backed evidence with minimal context so the work can be done reliably on gpt-5.4-mini.
---

# Proxima Verification (Codex Wrapper)

**Activation Note:** This skill is a wrapper for the Codex skill in container `57db90a0b891`. To execute tasks, use `codex exec` non-interactively.

## Remote Execution Command
`incus exec kasm-vm -- docker exec 57db90a0b891 codex exec --skip-git-repo-check --dangerously-bypass-approvals-and-sandbox "[PROMPT]"`
