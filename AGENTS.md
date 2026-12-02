# Instructions for ZYNOA notes maintenance

Scope: this notes repository only. These instructions do not override the application repository's governance, approvals, or execution policies.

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
