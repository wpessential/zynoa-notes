# Execution, recovery and privacy policy

## Run discipline

- Start from last actual verified checkpoint, not planned target. Read newest log and inspect all outcomes, including partial/blocked. Do not restart from foundation.
- Single-cell runnable Kaggle notebook plus identical Python source and validation evidence when needed. Keep exact runner and archive identity in authorized private storage.
- Maximize meaningful work per execution, with adaptive CPU threads/workers (up to four independent workers when justified), RAM guard and deadline. Approximate 9h total including backup reserve is a budget, not a guarantee or completion metric. Measure observed throughput and schedule feasible workload. Do not manufacture 30–60 blocks just to hit a count.
- Preserve independent tracks: GPU frozen research vs CPU experimental inference vs code review/fixture results. Never silently change prompt, tokenizer, cap, model, runtime or scoring protocol in a frozen comparison.
- Prioritize meaningful computational work when CPU available; if blocked, proceed with genuinely independent approved prerequisites rather than repeat failures or synthetic reports.
- No background work claims. Report what actually ran and what did not.

## Private recovery design

Original immutable private backup, GPU autosave and independent CPU sidecar are distinct. CPU never writes GPU source or original. Single writer per destination; do not start a new session while prior writer active. Exact private locators/pins live in private handoff.

GPU checkpoint scheme uses content-addressed blobs and packed binary files with manifest/index. Validate all sizes, hashes, paths, safe symlink targets and contiguous archives. Preserve original stage sources byte-for-byte. Back up on completion, partial pause and failure where possible. Verify fresh version-pinned remote readback before advancing stage/cell.

CPU stable transport uses a single snapshot envelope (canonical file bytes encoded and compressed, raw/compressed length and SHA-256; internal manifest binds per-file identity, parent, version, recipe and contiguous blocks). V44 failed readback; recovery used V43, not unverified latest. Preserve older reports, runners, candidate packages and parent manifests byte-for-byte. Keep pending local snapshot if write/readback fails. Verify remote private ownership, exact expected version increment, fresh pinned download and full decoded equality; detect concurrent version conflict. Single-writer discipline is not a distributed atomic lock. Never delete old versions or immutable original. Future independent redundant authorized backup recommended.

Kaggle API 2.0.2 warning is nonfatal in actual logs; do not upgrade blindly. C012 installed isolated bitsandbytes wheel, not broad environment upgrade. Recheck runtime on every recovery; keep secrets in configured secret store, never print values or expose to subprocesses unnecessarily.

## Evaluation and training safeguards

Never execute arbitrary model-generated code or reference assertions in a credential-bearing environment. Dedicated independently verified disposable isolation, no network/secrets/host mounts, per-job resource limits, explicit approval, controls first and bound result identities are required. Syntax validity is not code correctness.

External datasets remain quarantined until provenance, rights, license, quality, contamination, split and approval are verified. Heldout remains eval-only. V005 training not authorized; no external training. Preserve exact checkpoint evidence; weights alone do not prove optimizer resume.

## Public notes update

The owner requires a mandatory documentation gate for every substantive ZYNOA task, irrespective of the AI, tool or execution environment. Follow AGENTS.md: record intent before execution, meaningful checkpoints during execution, and actual results before task closure. Commit and read back the notes, return the commit link, and reconcile any pending notes before the next independent batch. Documentation failures must be visible, not silently ignored.


After every future session, write a dated entry and update current checkpoint in this repository. Include actual verified version, result, evidence scope, failures, resource metrics, next tasks and approvals. Put private checksums, raw logs, weights, source bundles, recovery locators and sensitive details in private storage only. Check destination visibility and read back committed notes. Application changes require their own authorized process.
