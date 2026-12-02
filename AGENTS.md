# Instructions for ZYNOA notes maintenance

Scope: this notes repository only. These instructions do not override the application repository's governance, approvals, or execution policies.

## Mandatory for every AI agent working on ZYNOA — non-optional documentation gate

The project owner requires every AI agent, coding assistant, researcher, automated worker and future conversation working on [ZYNOA](https://github.com/Vertex-Systems-Network/zynoa) to maintain [zynoa-notes](https://github.com/wpessential/zynoa-notes). This requirement applies even when the work occurs in another repository, Kaggle, a local environment, or a different AI conversation. Do not wait for the owner to ask for a notes update.

**No ZYNOA task may be reported as fully closed until its public-safe work record has been committed to this repository and the commit has been read back successfully. Documentation is part of the task, not optional follow-up.**

1. Before starting, read this repository and reconcile the latest actual checkpoint. Record the intended task, baseline, dependencies and acceptance criteria in the dated execution log before substantive execution.
2. During long or multi-stage work, record meaningful checkpoints and changes in direction, including partial progress, failed attempts, errors, fixes, skipped work and blockers. Never invent evidence or overwrite history.
3. Before delivering a final result or moving to a new batch, record what was actually done, artifacts and public-safe references, tests and results, decisions, resource usage where measured, remaining work and exact next actionable checkpoint. Update CURRENT-STATE.md and relevant history, architecture or roadmap files; append to CHANGELOG.md. Even read-only research, audits, planning, reviews, bug fixes, unsuccessful attempts and notes-only changes must be recorded. Keep planned and verified outcomes distinct.
4. Commit and verify the notes update on GitHub; include its commit link in the handoff. If access or write verification fails, retain a public-safe pending record and explicitly mark documentation pending. Reconcile that record as soon as authorized access returns, before starting another independent batch. Do not falsely claim closure or discard work already performed.
5. Protect private data: log public-safe summaries only. Detailed confidential evidence and exact recovery pins stay in authorized private storage. This gate never authorizes publishing secrets, bypassing access controls or altering production source without approval.

Short requests such as “next”, “continue” or a pasted execution log do not waive this rule. It applies to every substantive ZYNOA task, regardless of size, outcome or which AI performs it.


- Before new work, read README.md, notes/CURRENT-STATE.md, notes/ROADMAP.md, notes/OPERATIONS.md and the latest entries in notes/CHANGELOG.md.
- Resume from the latest actual verified checkpoint; never restart a completed stage or repeat a completed workload except explicitly justified regression/recovery verification.
- After each research or development session, update CURRENT-STATE.md and append a dated CHANGELOG.md entry. Update RESEARCH-HISTORY.md, ARCHITECTURE.md or ROADMAP.md when evidence or decisions change. Record success, failure, partial and blocked outcomes equally.
- Include source/runner identity, actual version and checkpoint, workload planned vs completed, runtime and resource metrics, tests and their scope, known limitations, next action, and evidence location (public-safe reference). Keep exact private recovery pins in the private handoff.
- Never report expected versions as actual; reconcile final remote verification and inspect outcome status. A saved failure report is not successful research. Do not silently overwrite previous evidence.
- Maximize useful work per execution, respecting hardware, dependencies, quota and verified backup reserve. No artificial reports or needless notebook swaps.
- This repository is public: do not publish raw private data, credentials, private dataset URLs, internal source bundles, model weights, hidden test answers, private prompts or sensitive recovery details. Verify visibility before any uploads.
- No production changes or training authorization are implied by updating these notes. Respect application governance, independent review and human approval.
- Preserve model independence: keep 8B research reproducible, benchmark larger foundations separately, do not transfer incompatible adapter weights, and distinguish total vs active MoE parameters.
- If a notes write fails, report it and retain a public-safe pending note; do not claim it was committed.
