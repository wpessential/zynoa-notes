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

## Proposed three-platform operating model — 2026-12-02

Owner requested clarity on the three Kaggle backups and how Kaggle, GitHub and HF work together. Last evidenced roles: immutable original V1, primary GPU V41, independent CPU V112. Exact private locators remain in private handoff. No live Kaggle inventory or size check in this step. Keep all three distinct; never merge, rename or delete originals for convenience. Kaggle remains primary execution/checkpoint system; GitHub holds governed source, runners, public-safe notes and tests; HF holds private redundant snapshots and model registry plus separate quota-bounded inference research. Current HF CPU V112 mirror verified; original and GPU mirrors proposed, pending rights, pinned inventory, hash/size audit, quota and scratch-space checks. Prefer complete recoverable copies with content-addressed reuse, including manifests and unique private adapters; pinned upstream references are dependencies, not independent backups. Do not silently omit unavailable weights. Use separate private namespaces/prefixes for original, GPU and CPU. Each successful future checkpoint: verify primary pinned remote readback, mirror only changed approved assets, verify HF revision and checksums, record independent statuses and private recovery ledger. On mirror failure retain primary success, retry idempotently; do not advance secondary pointer or erase prior good copy. Single writer per track/destination, optimistic commit guards; HF inference experiments have separate lineage and must not overwrite frozen Kaggle GPU stage or CPU results. HF/Kaggle RAM and GPUs cannot be pooled by this workflow. Before switching recovery source, verify full dependency closure and clean restore, not just listing. No paid service/training authorization. Next proposed step: read-only V1/V41 inventory and C013 preparation; execute mirror only after approval and storage verification.


Actual inventory amendment: pinned original V1 and GPU V41 together list 21,051,698,427 bytes, but free scratch disk only 13,895,401,472 bytes. Largest remote file 6,073,558,089 bytes. Do not stage both archives or duplicate full extracted trees. Use disk-bounded transfers, isolated scratch paths, streamed checksums/readback, private guarded commits and idempotent resume. Original 10 logical manifest paths require archive reconstruction review; transport fidelity is not restore closure. Confirm rights and at least 43 GB available included HF storage before transfer. No assumption of deduplicated billed storage.


Mirror implementation delivered: GPU first then original raw inventories, batch disk gates, source SHA-256, GPU pack member verification, guarded HF commits and pinned streamed readback, receipt object checks and private source-path catalog. Resume only unchanged verified objects; raw mirror is not restore closure. Keep source and existing CPU snapshot intact. No automatic future dual-backup integration yet. Remote execution still pending.


Actual V3 resume succeeded: 20 existing batch receipts reused and 20 remaining batches completed, all three raw mirrors now verified by owner terminal evidence. No further upload needed for these versions. Before treating HF as interchangeable recovery source, run bounded read-only restoration independent of Kaggle source, verify full logical hashes and links including 10 original indirect paths. Full clean runtime restore and automatic future dual-backup hooks still pending. Display widget errors after refresh do not invalidate subsequent successful final markers.


Actual B05 recovery drill passed its filesystem scope: independent HF-only CPU and GPU restore and original materialization, 803 exact original files plus 10 repacked archives (212 members, 9 verified inner manifests). Original exact workspace and runtime verification remain false. Keep original Kaggle source immutable; no claim of binary equivalence for repacked ZIPs. Next B06 integration must preserve primary checkpoint success when secondary mirror fails, independently verify pinned secondary readback, avoid duplicate payload and maintain idempotent receipts and explicit capacity/approval gates.


B06 reference implementation: require primary proof generated by a trusted caller after fresh version-pinned readback, validate local bytes, reuse previously verified raw object identities, upload changed whole packs/envelopes to content-addressed paths with quota/approval gates and parent-guarded commits; verify new bytes and separate immutable version catalog. Secondary failure returns pending with primary status intact; caller must persist pending status and retain recoverable primary staging. No automatic trigger or application integration yet. New delta format requires independent recovery validation before use as interchangeable primary. CPU envelope remains complete; no within-pack GPU dedup. Run read-only baseline check first, then integrate only in future authorized runners.


C013 V5 workflow: keep notebook private; use one complete execution rather than relying on interactive temporary model cache between conversations. Optional distinct private Kaggle model cache needs explicit creation approval and confirmed included capacity (model size + 1 GiB reserve), licensed public source only; create immutable V1, verify ownership/privacy and fresh SHA/size readback, never overwrite existing cache. Cache failure is separate from research backup status; only verified remote cache/checkpoint survive session loss. A fresh session must restore model bytes or download source; local-only unfinished results are not durable. V113 primary remains version-pinned, HF secondary independently gated.
