# Current state — 2026-12-02 (updated after C012 final log)

## Authoritative resume checkpoint (supersedes historical V106 references below)

CPU V112 / 109 verified reports; C012 final batch marker received. 72/960 maximum planned CPU responses, base/V001/V002/V003 14 each and V004 16. C104–C108 each partial; V003 time limit exit -9. C109 consolidated. Total 2854 output tokens over 38535.55 recorded response seconds (~0.074 tok/s), 13 EOS, 0/40 strict math, 1 parsed math; no behavioral code evaluation. Extended calls total 26926.74s. No optimizer updates, GPU writes, repo writes or generated code execution. GPU V41 Stage25 remains 356/576, 220 pending. Training not authorized, production not ready. Do not repeat completed C012 or blindly run remaining 888 CPU attempts under slow configuration.

ZeroGPU actual owner output: ZYNOA_ZEROGPU_SMOKE_PASSED; NVIDIA RTX PRO 6000 Blackwell Server Edition MIG 2g.48gb, 47.38 GiB visible, PyTorch 2.13.0+cu130. Synthetic numerical test only, not model performance. Private Space created and source verified earlier; 5 minutes/day free quota. V112 private HF mirror now verified by owner terminal log: 3,306,438 bytes, 143 logical files, 109 reports, matching source/envelope SHA-256 and revision-pinned readback. Authenticated MCP independently confirms file presence and size, reconfirmed live after owner visibility concern (nested CPU V112 folder inside one private dataset, not separate repositories); no fresh full MCP byte validation claimed. No Kaggle/GPU writes or training. Exact private recovery identities retained in private log. Do not redo mirror of V106 or V112. Full clean runtime restore not yet exercised; automatic future dual backup not yet implemented. Owner asked about the three Kaggle backups: original immutable V1, GPU V41, CPU V112. Original/GPU read-only inventory runner now delivered (zynoa-backup-inventory-v1-v41.py and matching single-cell ipynb). It checks owned private datasets, latest/pinned versions, paginated file sizes, targeted manifests, GPU pinned fingerprint and pack-index coverage, HF destination privacy and conservative capacity estimate. Local syntax/parity and synthetic fixtures passed; actual Kaggle SDK compatibility, remote inventory, payload hashes and restore remain untested until owner run. No writes or transfer. Actual ZYNOA_INVENTORY_COMPLETE received: original V1 latest=1, 1070 remote files/10,373,131,993 bytes, 813 logical files/18 links, 733 unique blobs; GPU V41 latest=41, 17 remote files/10,678,566,434 bytes, 997 logical files/18 links, 902 unique blobs, 15 packs. Both private-owned; manifest/fingerprint and pack index checks passed. Original 10 logical paths not directly listed need reconstruction review. Total 21,051,698,427 bytes, conservative HF free capacity threshold 42,120,174,070 bytes; actual free disk 13,895,401,472 bytes, largest file 6,073,558,089 bytes. Full payload SHA/restore/remaining quota not verified; zero writes/training. Next bounded per-file or sequential staged transfer after owner rights and >=43 GB confirmed unused HF storage; verify each source payload and HF pinned readback, preserve archive format and separate completion vs restore status. Do not download both whole datasets at once. Delivered zynoa-hf-mirror-v1-v41.py and identical single-cell notebook: GPU first then original, deterministic batches (48 files/512 MiB target, large file isolated), 2x batch size +768 MiB scratch guard, private HF destination, explicit rights/43 GB capacity approval, exact pinned source metadata, GPU pack member hashes, streamed pinned HF readback, guarded commits, per-batch receipts with object identity validation, private raw-file catalogs. Local syntax/parity and synthetic batch, pack, resume, interrupted transfer and corruption rejection tests passed. Actual remote transfer/SDK behavior and original reconstruction not tested; no upload by assistant. Actual owner preflight passed: private HF destination, 1087 files, 21,051,698,427 bytes, 40 planned batches, 13,895,376,896 bytes free disk, required free HF capacity 42,120,174,070 bytes. Approval false; zero uploads. Next owner confirms rights and >=43 GB unused included storage, enables approval and reruns same notebook; supplies completion/paused/blocked marker. Kaggle remains primary execution/checkpoint source; GitHub governed source/notes; HF redundant storage and separate short inference. C013 planned: speed-first CPU calibration (GGUF/llama.cpp and thread/cache/batch sweep) with separate protocol; no large repetitive run. ZeroGPU short 8B inference calibration before larger model attempts. GPU quota still unconfirmed. No new training.

## Prior checkpoint history (historical, not current)


## Resume anchor

Latest supplied log: C012, ending with CPU_REMOTE_BACKUP_VERIFIED V106, 103 checkpoint reports. C012 has not been shown to finish; C104–C109 outcomes are unknown. The user subsequently reported a long-running session. Do not start another writer while it is active. If stopped, recover the latest compatible verified snapshot and inspect partial results before running new work. V112 is the intended target, not confirmed.

| Track | State |
|---|---|
| CPU | V106 / C103; C097–C103 saved |
| GPU | V41; stage 24 complete; last cell 201, next 202 |
| GPU baseline | Base 192/192; V003 164/192; V004 0/192; total 356/576; 220 remaining |
| V005 | Original-only plan 720 train / 240 validation; 90 planned updates, 0 actual |
| External training | 0 approved rows |
| Behavioral coding | 100 eligible candidate jobs + 48 controls sealed; 0 actual executions |
| Production | Not ready; no production deployment or live provider calls evidenced by CPU runners |

## C012 actual progress

Bitsandbytes 0.50.2 isolated CPU wheel passed NF4 smoke test. Pinned assets restored. PyTorch 2.11.0+cpu, Transformers 5.20.2, PEFT 0.21.2, Accelerate 1.15.0. All five model loads succeeded and produced output; not a quality comparison.

| Checkpoint | Outcome | Responses |
|---|---|---:|
| C097 | NF4 CPU backend smoke passed | — |
| C098 | Pinned assets recovered | — |
| C099 | Base partial pilot | 4 |
| C100 | V001 partial pilot | 4 |
| C101 | V002 partial pilot | 4 |
| C102 | V003 partial pilot | 4 |
| C103 | V004 partial pilot | 5 |
| C104–C108 | Extended inference | Unknown |
| C109 | Consolidation | Unknown |

Pilot total: 21 of maximum 960 planned responses. Five pilots took about 11,904 seconds combined (3h 18m), about 567 seconds per recorded response including overhead. Peak observed RSS ~5.3–5.5 GiB. Load ~17–26s. No reported pilot inference errors. CPU track uses reduced caps, is not GPU baseline parity. Never mix result sets.

## Hardware and next action

Observed Kaggle CPU: 4 cores, 30 GiB total RAM, ~28.8 GiB available at start, ~19.5 GiB free disk. GPU configuration historically dual T4; quota unavailable at last explicit check. GPU quota status must be rechecked. GitHub supports source/CI, not a free VRAM extension.

First obtain latest C012 log and reconcile actual backup and per-model completed IDs. If active, no competing execution; if interrupted, use compatible resume logic. Once settled, prioritize measured CPU backend/thread/batch optimization and remaining useful work. When GPU returns, resume R024b missing 220 frozen generations. Do not promote a model or train V005 until gates pass.

## Optional infrastructure research

Hugging Face assessment documented in [HUGGING-FACE.md](HUGGING-FACE.md). Actual V3 terminal log confirms private repository access, scoped write authorization, 27-byte synthetic upload and commit-pinned readback, final ZYNOA_HF_SETUP_COMPLETE. huggingface_hub 1.33.0, fine-grained token. Earlier 403 no longer blocks connection; exact historical cause unknown. Full checkpoint mirroring/restoration and actual ZeroGPU allocation not verified. No real project artifacts transferred, no paid compute or training. CPU/GPU resume anchors unchanged. Owner confirms C012 remains active. Actual V106 mirror inventory passed (3,290,198 bytes, 137 logical files, 103 reports, private destination); upload deliberately disabled. Next: owner confirms transfer rights and included free capacity, then rerun existing mirror with approval/capacity flags and require pinned readback. ZeroGPU smoke still pending. HF MCP now authenticated and read-only inspection passed: free personal account, one private dataset containing only metadata and exact synthetic canary, no visible models or Spaces. Owner billing screenshot confirms displayed private usage 0/100 GB, public 0/6.9 TB, ZeroGPU 0/5 minutes, current charges $0.00; private capacity sufficient for 25 MB mirror gate (rounded UI, not byte-exact). Actual V106 mirror absent; MCP lacks direct local file upload and hardware selection. Owner New Space screenshot shows Gradio and ZeroGPU Free selected; free hosting option offered; owner created private Gradio GPU lab, authenticated MCP file listing verified README and missing app.py. Runtime details endpoint unavailable. Actual startup log now reports Gradio server listening; MCP verified installed app.py. Ignored asyncio cleanup warnings did not block reported startup. GPU smoke invocation/result still pending. No paid compute used. Do not interrupt C012; reconcile its final state before any new research.

## Source and limits

Evidence: private Master Handoff dated 2026-12-01, user-pasted C008–C012 Kaggle logs and subsequent owner scaling decision. Current private manifest pins and exact runner files remain in private handoff/backup. No fresh private Kaggle download or application repository integration performed by this notes update.


## Latest mirror correction — 2026-12-02

Approved run reported UnboundLocalError at PINNED_METADATA before any completed track. Owner clarified approval assignments were added inside main(), below the preflight reference. This explains Python local-variable shadowing; reproduced using the delivered source and equivalent minimal control flow. Corrected v2 single-cell notebook and matching Python pass approval/capacity as explicit main parameters, enable approved flag at module scope per owner request, retain 43 GB capacity gate and add sanitized function/line diagnostics. All other transfer helper ASTs unchanged, compile and notebook parity passed. Run only if rights and >=43 GB unused included HF storage confirmed; no manual edits needed. Actual V2 subsequently completed GPU V41 raw mirror and original batches 1–11, then hit Kaggle download HTTP 429 at original batch 12; see latest status below.


## Historical mirror resume anchor — 2026-12-02 (superseded by completion below)

GPU V41 raw mirror verified: 9/9 batches, 17/17 files, 10,678,566,434 bytes, 902 GPU blob members, zero direct mismatches; full restoration false. Original V1 11/31 batches, 114/1070 files verified; 956 files in 20 remaining batches, last failure Kaggle HTTP 429 in download_one at batch 12. CPU V112 remains verified. Authenticated MCP confirms GPU and original HF namespaces; exact private revisions/catalog hashes remain private. Delivered V3 single-cell notebook and identical Python preserving V2 plan/receipt/verification helpers. 3s minimum interval between per-file download starts; at most one 429 retry, respecting Retry-After (minimum 180s cooldown); if wait exceeds 600s or second 429, safely pause and honor reported cooldown before rerun. Other errors remain fail-closed. Local compile/parity/unchanged helper AST and mocked pacing/429 tests passed. Remote V3 execution pending; do not restart or reupload verified batches, no separate parallel writer. Full restore and automatic future dual backup still pending. No Kaggle writes/training. Next run V3 after rate-limit cooldown and confirm available capacity/rights.


## Authoritative mirror completion — 2026-12-02

Actual V3 owner log ZYNOA_ORIGINAL_GPU_RAW_MIRROR_COMPLETE: GPU V41 9/9 and original V1 31/31 batches, 1,087 remote files and 21,051,698,427 bytes total, 902 GPU blob members verified. GPU 17 files/10,678,566,434 bytes, original 1,070 files/10,373,131,993 bytes; zero direct manifest mismatches on both. First 20 batches resumed using receipts; remaining 20 original batches (956 files) completed. Original 10 indirect manifest paths still require reconstruction. Both raw mirrors have revision-pinned verified catalogs; exact private recovery pins retained in owner logs. CPU V112 prior mirror remains verified (3,306,438 bytes, 143 logical files, 109 reports). All three transport mirrors complete; combined logical remote payload 21,055,004,865 bytes, not actual billed storage. Owner reports widget-display warnings after page refresh; subsequent batch and final completion markers demonstrate warnings did not prevent transfer. No Kaggle writes or training. HF connector unavailable for fresh independent listing in this turn; actual final owner log is evidence. Do not rerun mirror. Next read-only HF-only recovery test, bounded scratch, original indirect path closure, then automatic incremental dual-backup integration and C013/ZeroGPU research. Full restore and future automatic synchronization not yet verified.


## B05 independent recovery drill delivered — 2026-12-02

Delivered zynoa-hf-recovery-b05.py and matching one-cell notebook. Uses only HF_TOKEN and pinned HF revisions/catalog hashes from actual owner logs, no Kaggle dataset credentials or downloads. CPU V112 fresh envelope and member hashes then materializes 143 files; GPU V41 reads manifest/index and all 15 packs/flat groups, hashes 902 members, materializes 997 logical files/18 links via temporary content store; original V1 streams all 1070 raw files, uses exact digest matches and reconstructs indirect ZIPs from catalog-verified extracted members, checks evidence inner manifests when available, separately reports exact vs repacked binary results. Source bundle without inner manifest is raw-catalog-authenticated only, not original binary or execution trust. Temporary workspaces deleted per track; disk guards, path/link validation, no execution, training, remote writes or deployment. Local compile/parity and synthetic path/link, catalog, pack, repack/member mismatch, streamed size/hash rejection tests passed. Real HF-only remote restoration and disk behavior pending owner run; no model runtime load attempted. Next capture ZYNOA_B05_COMPLETE or BLOCKED, then evaluate remaining recovery gaps before dual-backup integration. No HF connector verification claimed this turn.


## Authoritative B05 recovery result — 2026-12-02

Actual owner log ZYNOA_B05_COMPLETE in 583.8 seconds. CPU V112 restored 143 logical files and 109 reports, envelope 3,306,438 bytes and pinned manifest/envelope identity checked. GPU V41 restored 997 logical files and 18 links, all 15 packs, 902 verified blobs, 17 raw files / 10,678,566,434 bytes. Original V1 checked all 1,070 raw files / 10,373,131,993 bytes and materialized 813 logical files and 18 links: 803 exact files, 10 repacked archives, 212 archive members and 9 inner manifests verified. Original exact_workspace=false; one archive lacks verified inner manifest, and repacked ZIPs are not original binary identities. Total 1,953 logical files materialized across tracks. Start free disk ~20.94 GB, not measured peak. Zero Kaggle source reads, Kaggle writes, HF writes or training; runtime_verified=false. B05 completed within its defined filesystem scope; no repeat transfer or recovery needed at these versions absent a specific regression. Next B06 incremental dual-backup integration: preserve Kaggle primary checkpoints and independently verified HF secondary status, idempotence, fail-closed approval and capacity gates, separate CPU/GPU tracks. Actual model runtime load remains an independent future test; do not claim exact original workspace or production readiness. C013 speed-first CPU and bounded HF01 8B inference remain subsequent work.
