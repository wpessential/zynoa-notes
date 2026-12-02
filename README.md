# ZYNOA — Research & Development Notes

This is the dedicated living notes repository for [Vertex-Systems-Network/zynoa](https://github.com/Vertex-Systems-Network/zynoa), as designated by the project owner. It records research, development candidates, execution results, decisions, blockers, and future plans. It is not the application source repository or a model-weight backup.

**Snapshot: 2026-12-02 (Asia/Karachi).** C013 completed at CPU V113 / C110 with 23 GGUF calibration generations and verified Kaggle primary; HF canonical CPU B06 V113 verified; V113 exact raw secondary envelope and receipt are now verified in a separate recovery namespace (B06 catalog and HF-only 146-file workspace restoration verified). All three prior private HF raw backup mirrors were verified by owner-run logs; HF-only filesystem recovery drill completed for all three tracks (original V1 includes 10 repacked archives); exact original binary recovery and full restored-workspace model runtime verification remain pending. GPU V41 remains the last confirmed GPU checkpoint.

| Track | Latest reported evidence |
|---|---|
| Native foundation | Qwen3-8B, pretrained foundation with experimental V001–V004 LoRA adapters |
| CPU | V113, 110 reports, 23 C013 GGUF calibration generations; Kaggle V113 verified, HF B06 V113 canonical verified; V113 separate raw envelope and receipt verified; B06 catalog and HF-only workspace restore passed |
| GPU | V41, 24 completed stages, cell 201; Stage 25 partial, 356/576 generations |
| Training | V005 planned, zero optimizer updates; training not authorized |
| Scaling | 14B next candidate; 30B-A3B ambitious target; 32B dense experimental; 200B+ future infrastructure |
| Product | Hybrid six-studio platform; reference candidates only, not production ready |

## Read in this order

1. [Current checkpoint](notes/CURRENT-STATE.md) — resume here, not from the beginning.
2. [Research history](notes/RESEARCH-HISTORY.md) — foundation, training, GPU and CPU evidence.
3. [Architecture and development](notes/ARCHITECTURE.md) — platform boundaries and implementation status.
4. [Roadmap and scaling](notes/ROADMAP.md) — prioritized gates and model expansion.
5. [Execution and recovery policy](notes/OPERATIONS.md) — backup, resource budgets and verification.
6. [Decision and execution log](notes/CHANGELOG.md) — append new results and decisions.
7. [Hugging Face infrastructure assessment](notes/HUGGING-FACE.md) — optional storage, short GPU inference and resource limits.
8. [Contributor/agent instructions](AGENTS.md) — mandatory continuity and update rules.

The owner requested that all future ZYNOA research and development sessions maintain this repository. Before new work, read current state and reconcile newer verified logs. After each session, update these notes with actual results, failed/partial outcomes and the next actionable checkpoint.

## Mandatory AI work-record policy

**Every ZYNOA task must be documented here, without needing a reminder from the owner.** All AI agents and future conversations must read the notes before work, record the task and meaningful progress, and commit and verify the results before declaring the task closed. This includes research, planning, code changes, tests, Kaggle runs, failures, partial work and next steps. See the binding workflow in [AGENTS.md](AGENTS.md). If GitHub access is unavailable, retain a public-safe pending note and report the documentation blocker rather than claiming full closure. Private evidence stays private.


## Evidence and privacy

This is a **public-safe summary** of the private Master Handoff and user-supplied execution logs, not an independent re-download or verification of private artifacts. Raw datasets, private dataset locators, private recovery pins, embedded source bundles, credentials and model weights stay in authorized private storage. Do not treat a planned target, locally simulated backup, checkpoint count or reference test as actual model quality or production readiness.

The owner confirmed Vertex-Systems-Network/zynoa as the canonical application repository on 2026-12-02; authenticated access and active ANPOS instance identity verified. The old wpessential/zynoa reference is superseded. Connectivity-only closure is the active task; CPU V113 secondary and new-catalog recovery remain pending.

Connectivity update: owner-run Kaggle read-only probe passed pinned Git source and authenticated private HF read. CPU V113 secondary write and new-catalog recovery remain pending; no new research.

Scoped connectivity update: owner-run private HF dataset and Space writes, HF runtime Git read and V113 pinned Kaggle read passed. Basic three-way links are functional; V113 secondary, B06/GPU hooks and automated orchestration remain pending.

V113 raw secondary update: actual owner execution passed exact envelope mirror, independent decoded JSON recovery and receipt verification; live HF file listing and receipt corroborate. No automatic integration or full workspace recovery claimed.

V113 workspace update: actual owner V2 HF-only recovery verified manifest and 146 files; manifest-bound V5 source candidate recovered but not executed. Canonical B06 catalog and full runtime verification remain pending.

Latest CPU closure: V113 canonical B06 catalog and secondary recovery verified by actual owner run; live HF catalog/object presence corroborated. Future unattended orchestration and GPU hook remain pending.

Core connectivity and existing CPU/GPU backup evidence are sufficient to stop repeated diagnostic runs; future GPU live hook and unattended orchestration remain separate open engineering gates, to be integrated with substantive authorized work.
