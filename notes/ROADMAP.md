# Roadmap — evidence-led execution and model scaling

Owner decision 2026-12-02: retain the current 8B research foundation, use Kaggle + GitHub resources efficiently, plan toward 14B and 30B MoE, investigate 32B dense, and make the architecture capable of future 200B+ foundations. No training or paid infrastructure authorization is implied.

## Immediate gated sequence

1. C012 final reconciled; V112 / 109 reports, 72 CPU responses. Private HF mirror and pinned readback passed, independently corroborated by MCP file listing. Do not repeat C012 or this mirror. Full restore and automatic future dual backups remain engineering gates.
2. C013 (proposed, not delivered): benchmark CPU generation speed using fixed new calibration prompts, actual tokens/sec, TTFT, RSS, threads, batch sizes, cache and prompt lengths. Investigate GGUF/llama.cpp and compatible quantization as a separate runtime/protocol. Do not mix with frozen GPU or NF4 scores. Compare output/quality and resource use; avoid blind dependency upgrades.
3. GPU R024b when quota available: frozen Stage25 220 missing generations, preserve exact identities/greedy 768 cap and prior 356. Complete 576 only with verified evidence.
4. R025: independently validate dedicated disposable credential-free/network-free isolation; obtain approval; run 48 frozen reference controls first, then eligible candidate jobs. Track missing/ineligible/infra failure separately; no arbitrary generated code in Kaggle credential-bearing session.
5. R026: independent math and actual code comparison, paired uncertainty, quality and latency/regression analysis; no automatic promotion.
6. R027: actual model checkpoint/optimizer/scheduler/RNG/data cursor interruption equivalence.
7. R028: V005 original-only 720/240, 90 planned optimizer updates, checkpoints 30/60/90 only after explicit approval and prerequisites; no external data.
8. R029–R030: independent V005 eval, ablation, quality and promotion review.

Parallel CPU/GitHub work when useful: source-compatible review and actual dependency build; native model endpoint; hybrid gateway; distributed DB-backed workflow/ledger; retrieval evaluation and real permissioned tools; then vertical studio slices. No needless synthetic report batches. Read application governance before any actual integration.

## Scaling plan

| Candidate | Total / active params | Role | Status with current resources |
|---|---|---|---|
| Qwen3-8B | 8B / 8B | Current Core reference | CPU inference and prior T4 pilot QLoRA evidenced |
| Qwen3-14B | 14B / 14B | Next dense candidate | Test inference and QLoRA feasibility, not verified |
| Qwen3-30B-A3B | 30B / ~3B | Ambitious Pro MoE | Inference/QLoRA experimental; memory, disk, sharding and kernel gates |
| Qwen3-32B | 32B / 32B | Dense comparator | Tight resource budget; experimental inference only initially |
| 70B+ | varies | Future larger service | Dedicated infrastructure likely |
| Qwen3-235B-A22B or equivalent | 235B / ~22B | Future Ultra | Not practical on current Kaggle; dedicated hardware required |

Model names are candidates, not trained ZYNOA releases. No requirement to train every intermediate size. Reconfirm model card, revision, license, format and runtime before downloading. Public model-family reference: https://github.com/QwenLM/Qwen3

Current hardware evidence: 4 CPU cores, 30 GiB RAM, ~20 GiB free disk; historical dual T4 (nominal 32 GB aggregate VRAM, not a pooled device). GPU availability unknown now, last explicit quota blocked. GitHub Actions is useful for independent development/CI, not additional free GPU memory. All experts need storage even if only a subset is active per token.

Raw 4-bit theoretical weights: 14B ~7 GB, 30B ~15 GB, 32B ~16 GB, 200B ~100 GB, 235B ~117.5 GB (decimal). Real quantization metadata, buffers, cache, activations, sharding, disk staging and training state add overhead. Practical 30B/32B viability is unverified, not guaranteed. Avoid downloading a model that cannot fit with backup and runtime reserve.

## Optional Hugging Face track

See [Hugging Face assessment](HUGGING-FACE.md). Proposed: private redundant storage, pinned foundation discovery, quota-limited ZeroGPU experiments and possible community grant. This does not replace Kaggle training or authorize paid jobs, external data transfers or checkpoint migration. Validate eligibility, licensing and restore before use.

## Migration gates for every larger model

Pin model and license; estimate actual weight/disk/RAM/VRAM requirements; verify runtime and kernel support, then test small inference and record resource/quality metrics. Freeze baseline, re-tokenize approved data, adapt LoRA target modules and training config, prove checkpoint/resume, run approved pilot, independent evaluation and promotion review. Preserve existing 8B and adapters. Existing weights cannot simply be copied to different architecture. Reusable assets: data schema and approved data, evaluation contracts, RAG, tools, ModelGateway, agents, platform, versioned backup design. Model-specific work: tokenizer, training, quantization, serving, resource tuning and quality gates.

Future 200B+ self-hosted customization of a pretrained open-weight model is distinct from independently pretraining a 200B foundation from scratch. The latter requires vastly greater data and compute. Do not claim frontier parity on parameter count or pilot loss alone.

## Product release gates

D01 independent evaluation; D02 repo alignment; D03 actual native endpoint; D04 hybrid integration; D05 data clearance and approved advanced training; D06 independent production assurance. Release needs real auth and tenant isolation, billing/metering, provider/privacy controls, security review, observability, fault/load tests, migrations, restore/rollback and explicit human release approval. Build six studios in vertical slices; each modality gets its own capability/quality/safety evidence.

No numeric overall completion percentage. Checkpoint counts do not measure product readiness.


## 2026-12-02 checkpoint amendment

C012 final actual checkpoint V112 / 109 reports; 72/960 responses, ~0.074 recorded output tokens/sec, 0/40 strict math under incomplete reduced-cap protocol. V112 private HF mirror and pinned readback passed; full fresh runtime restore still pending. Do not rerun C012 or re-upload V112. C013 speed-first small calibration: separate GGUF/llama.cpp candidate protocol with bounded fixed prompts, actual load/TTFT/tok/s, RSS, thread/cache/batch sweeps and output comparison; preserve existing evidence. Actual ZeroGPU synthetic smoke passed on Blackwell MIG 47.38 GiB, PyTorch 2.13.0+cu130; free quota 5 min/day, so short 8B inference calibration before 14B/30B, no guarantee of larger model fit or training feasibility. GPU frozen baseline still needs 220 responses and remains separate.


## Three-platform integration clarification — 2026-12-02

Proposed read-only original V1 and GPU V41 pinned inventory (size, hash, rights, dependency closure, quota/scratch requirements), then approved private mirrors with revision-pinned readback and restore test. CPU V112 mirror already done. Keep independent checkpoint lineages and incremental dual-backup hooks; Kaggle primary, HF secondary storage and bounded GPU calibration, GitHub source/notes/CI. No resource pooling or automatic synchronization assumed. C013 and R024b remain distinct next research gates; no training authorization.


Actual mirror checkpoint update: CPU V112 and GPU V41 raw mirrors verified; original V1 11/31 batches, 114/1070 files, paused by Kaggle HTTP 429 at batch 12. Resume unchanged verified receipts with delivered rate-limit-aware V3 after cooldown; no repeated transfer or parallel writers. Full logical restoration and automatic dual-backup integration remain pending before switching primary recovery sources.


Mirror completion update: actual V3 owner final log verifies all 40 original/GPU batches and CPU V112 prior verification. No repeat upload. Next HF-only bounded restore validation (including original 10 indirect paths), then automatic incremental dual-backup hooks and speed-first C013/short ZeroGPU 8B calibration; frozen GPU Stage25 still 220 pending. Transport integrity does not imply production or training readiness.


B05 delivered: HF-only recovery drill with pinned catalogs, all raw byte verification, temporary CPU/GPU/original workspace reconstruction, exact vs repacked archive distinctions. Local synthetic validation passed; owner remote run pending. Full model runtime load and any original binary gaps remain separate gates. Then automatic incremental dual backup and C013/ZeroGPU calibration. No new training.


Actual B05 complete: HF-only recovery passed CPU/GPU filesystem reconstruction and original materialization with 10 repacked archives (803 exact of 813 files). 583.8s, no Kaggle source reads, remote writes or training. Exact original archive binary and model runtime verification pending. Next B06 idempotent incremental dual-backup integration, then C013/HF01 separate performance tests. Keep primary Kaggle and independently verified HF recovery status distinct.


B06 reference helper delivered, local compile/parity and 11 in-memory tests passed. Owner HF-only baseline validation pending; actual future primary checkpoint hook, remote write/readback and new delta catalog restore validation remain required. C013 should integrate the helper after actual primary verification, and future approved GPU runner should reuse exact raw packs without changing frozen evidence. No automatic sync or training claimed.


B06 actual reference validation passed (three baseline identities, 779 unique raw objects, 11/11 in-memory fixtures). Live hook/new checkpoint test explicitly false; B06 operational completion remains pending. Next C013 bounded CPU performance calibration with trusted primary-readback hook and independently verified secondary mirror, followed by new-format recovery test. Separate GPU integration and HF01 inference. Do not rerun existing baseline tests or upload existing backups unnecessarily.


C013 delivered: separate pinned 8B GGUF CPU calibration with up to 23 new generations, thread/batch/context and cache comparisons; one new CPU checkpoint after actual valid profile, optional verified-primary B06 secondary hook and new-catalog recovery check. Local simulated validation passed, actual runtime and remote writes pending. Owner confirms secondary rights/capacity before enabling. No frozen GPU evidence change or training. HF01 remains independent next model-runtime experiment.


C013 V1 interrupted without result; V112 remains last evidenced checkpoint. V2 diagnostic runner delivered with resource/progress reporting and exact legacy checkpoint resume; actual remote results pending. Do not advance to new research or claim live dual-backup verification until C013 actual result reconciled.


C013 V2 stopped twice during GGUF download before model load. V3 bounded-range transfer repair delivered and locally tested; actual remote result pending. No new research stage or V113 confirmation until real calibration and primary readback succeed. If first bounded request also terminates, investigate Kaggle platform or alternate official Hub transfer, not blind repeated executions.


C013 V3 repeated interruption at 3.36%: pivot to separately provisioned exact GGUF Kaggle input and verify size/hash before adapting runner. No inference or V113 yet; no repeated direct transfer.


C013 V4 fresh notebook alternative delivered at owner request: no attached inputs, 30s health check and pinned official Hub client transfer rather than custom ranges. Local mock validation passed; actual Kaggle outcome pending. No manual 5 GB transfer required, no new checkpoint yet. Keep existing backups intact.


C013 V4 also interrupted during 10-second clean-session heartbeat, before external I/O. Pause research execution; minimal no-I/O interactive vs private saved-run health test is next. No confirmed platform-wide outage or V113.


Minimal session test reported working by owner. Isolate resource monitoring and then C013-specific stages in the working notebook before resuming full calibration; no blanket Kaggle outage conclusion.


Isolated resource probe passed (30s, six samples, stable peak RSS). Next bounded public HF metadata connectivity check; keep C013 full execution paused until diagnostic evidence supports resumption.


Public HF metadata connectivity passed three HTTP 200 probes (mean 0.167s). Next SDK metadata and limited 8 MiB range transfer in working notebook plus post-transfer heartbeat; C013 full run remains paused.


SDK metadata and isolated 8 MiB range transfer with 15s heartbeat passed. Next bounded sustained 256 MiB streaming probe and 30s heartbeat; no full C013 rerun until diagnostic evidence supports it.


Sustained 256 MiB range probe passed in 20.33s plus 30s heartbeat. Next independent full pinned GGUF download to exact V4 same-session cache, strict size/SHA validation before reuse; no repeat small probes, no remote checkpoint mutation during download. Root cause not established.


Owner reports isolated full model download complete. Next verify exact cache length/SHA in same runtime and resume existing V4 cell with verified cache reuse, no restart or repeated download. V113 remains unverified.


Owner lost temporary GGUF when session destroyed. V5 single-cell workflow delivered with validated paced downloader and optional create-only verified private model cache; same calibration and checkpoint/secondary gates, exact legacy resume. Use one private saved execution if supported, no manual intermediate handoff; no actual cache creation or V113 until verified logs. No automatic duplicate cache writes or training.


C013 calibration complete in actual V5 execution: CPU V113/110 reports primary verified, 23 generations, selected 4/128/1024. HF secondary approval pending and new-catalog recovery not yet verified. Next exact V5 resume with authorized secondary capacity, no new model download or calibration/primary write. Model cache was not created; do not provision it by repeating completed C013. HF01 independent inference after secondary closure; GPU integration/remaining R024b subject to quota. No training.


Three-platform audit: architectural roles aligned; actual live HF listing confirms CPU mirror V112 only and existing original/GPU tracks, private ZeroGPU Space running metadata. Finish V113 secondary-only resume and delta recovery, extend approved GPU checkpoint hook, perform HF01 actual inference. Main GitHub application access still 404; verify identity/access/governance before controlled source integration or CI orchestration. No claim of automatic continuous synchronization or pooled compute.


Connectivity-only closure amendment: canonical application identity/access resolved (Vertex-Systems-Network/zynoa, active ANPOS). New research paused at owner request. First read-only Kaggle-to-Git/HF probe, then existing V5 secondary-only resume with rights/capacity confirmed; validate new catalog and independent recovery. GPU live backup hook, HF runtime-to-Git integration and governed orchestration remain separate open connectivity gates. Do not advance HF01 or R024b until owner closes connectivity scope.


Owner-run connectivity probe passed Kaggle-to-Git and Kaggle-to-private-HF pinned reads. Next exact V5 secondary-only resume and new-catalog recovery; no new research or repeat read probe.


Scoped runtime path: private Kaggle bootstrap first, then exact V5 secondary-only closure and separately approved GitHub read gate. Public workflow reference is inactive; no unattended sync claim. GPU hook and governed orchestration remain open.


Actual scoped runtime connectivity passed; exact V5 source not found. Separate exact V113 raw-envelope mirror/recovery is the next bounded closure step, distinct from B06 catalog and workspace restoration. Keep research paused; automation not active.


Actual V113 raw mirror and HF envelope recovery passed. No repeat upload. Next exact B06/source and workspace contract recovery, then GPU automatic hook and governed orchestration; canonical CPU catalog still V112. No new research until connectivity scope reconciled.


V113 workspace recovery candidate delivered; verify actual manifest and all member bytes through HF-only temporary restoration before catalog integration. Unknown schema must fail closed. No duplicate raw backup or new research.


V113 workspace V1 verified envelope but blocked at manifest discovery (146 root entries). V2 exact-digest discovery and independent transport-only diagnostics prepared; await actual output before claiming manifest/workspace recovery or B06. No repeat raw mirror.


V113 workspace recovery V2 actual pass: 146/146 files, manifest-bound source candidate recovered. Next inspect exact V5 runner contract, then B06 catalog recovery, GPU live hook and governed orchestration; no repeat raw transfer or workspace recovery.


V5 recovered source inspected; secondary-only wrapper prepared with exact existing V113 guard and original B06 helper. Actual catalog closure pending owner execution; do not rerun calibration. Then GPU hook and governed orchestration.


V113 live B06 catalog and independent secondary recovery passed. CPU closure complete at this checkpoint; next exact GPU V41 checkpoint hook review, then governed orchestration. No repeat CPU transfer or calibration.


GPU V41 existing raw objects reusable under B06 contract. Bounded HF-only source discovery candidate delivered; live GPU hook, fresh primary proof, GPU catalog closure and governed orchestration remain pending. No duplicate payload upload or new research.


Owner requests avoiding fragmented diagnostic runs. Core connectivity and existing backup gates are verified; no more repeat baseline runs. GPU hook adapter ready locally, wire into next authorized GPU save/readback; unattended scheduling separate. Recommend owner-authorized return to R024b/HF01 and real application work, not more standalone connectivity notebooks. Training and deployment remain gated.


While Kaggle GPU quota is blocked, prioritize actual native model serving and source-compatible review. Local native adapter candidate passed 18 HTTP fixture tests; next live verified CPU model endpoint and governed application integration, no repeat connectivity diagnostics.
