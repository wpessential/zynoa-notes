# Research history

This ledger summarizes historical actual user-reported research evidence. Counts represent reports, fixtures, responses or optimizer steps as labeled, not interchangeable product features. No private payload is included.

## Foundation and model lineage

Base: pretrained unsloth/Qwen3-8B-bnb-4bit, pinned in private recovery ledger. 4-bit QLoRA experiments, not training from scratch. R004 foundation recovered; 16/16 pipeline, 154 documents / 747 RAG chunks.

| Model | Train / validation / test | Updates | Validation loss |
|---|---|---:|---|
| V001 | 48 / 24 / 24 | 12 | .316263 → .026199 |
| V002 | 40 / 10 / 10 | 5 | 8.730015 → 2.881658 |
| V003 | 216 / 36 / 36 | 27 | 3.004969 → .628911 |
| V004 | 360 / 90 / 0 used | 45 | 3.254026 → .781804 |
| V005 | planned 720 / 240 / 0 used | 0 of 90 | Not trained |

Loss reduction alone does not demonstrate improved general capability. LoRA weights bind to their exact foundation; V003/V004 are independent base pilots. Historical weight-only checkpoints are not proven full training-resume state.

## GPU research stages

| Stage | Scope and findings |
|---|---|
| Foundation R004 | Recovered base/V001/V002, RAG smoke and comparisons; V001 formatting improved but no demonstrated broad accuracy gain. |
| 1 | Audit: base 26/28, V001 25/28, V002 24/28 objective checks; semantic reviews pending. |
| 2–3 | External acquisition and token/quality quarantine: 1120 rows; 910 review, 16 held, 194 deferred. No training clearance. |
| 4–5 | Greedy comparison: base 11/24, V001 12/24, V002 10/24; original 288-row family-split pilot. |
| 6–7 | V003 training and diagnostic; heldout base/V003 both 12/36 strict; target formatting and numeric mismatch identified. |
| 8 | Thinking mode base/V003 24/24 numeric vs 0/24 direct in narrow fixture; token budget confounded. |
| 9–10 | Fresh 12-task profile experiment, 72 outputs; think768 base 5/12, V003 9/12; exploratory Pareto/paired analysis. |
| 11 | Licensing/provenance audit, zero external rows cleared. |
| 12 | 2400 original synthetic rows, family-disjoint 1440/480/480 split. |
| 13 | V004 independent pilot, 45 updates. |
| 14 | 108 actual responses; direct base 20/24, V003 19/24, V004 17/24; numeric thinking 12/12, 12/12, 9/12. |
| 15 | 264 routing replay traces; retrospective oracle not validated live router. Format validity != correctness. |
| 16 | 72 agent episodes; 20/24 per model; untrusted content 0/4 each; simulated read-only tools. |
| 17 | 72 orchestration episodes, 24/24 each policy; filtered projection reduced raw-note exposure on fixtures; no hybrid accuracy gain shown. |
| 18 | 56 timed runs / 76 responses on T4. Static cached batch4 ~23.70 output tok/s vs single ~12.03; no-cache ~7.98. Narrow synthetic load, not service performance. |
| 19 | Provider-neutral gateway reference: 38/38 synthetic tests, zero real provider calls. |
| 20 | Consolidation: 19 archives / 227 members checked. |
| 21 | Fresh authored holdout, 96 outputs; direct 17/24,18/24,17/24; thinking 3/8,5/8,5/8 for base,V003,V004. |
| 22 | Frozen independent GSM8K/MBPP eval-only pool (1576), pilot 48 math + 48 code; no external training approval. |
| 23 | Original split and exclusion audit; exact/lexical checks, not semantic contamination proof. |
| 24 | V005 preflight: two longest backward passes, 90 planned updates; zero optimizer steps, training not authorized. |
| 25 | Partial independent baseline: 356/576; V003 28 and V004 192 remain. GPU V41, stage not completed. |

Stage 25 partial strict math: base direct 33/48, V003 direct 32/48; base thinking 27/48, V003 thinking 34/48. V004 absent. Code syntax direct base 48/48, V003 33/34; thinking base 10/48, V003 9/34. Syntax is not behavioral correctness. 164 available code responses, 100 eligible, 64 ineligible, 124 still missing. No promotion conclusion.

## Data governance

Original corpus 2400 rows across 30 families; train 1440, validation 480, test 480. Math/programming 600 each, debugging/tool 400 each, instruction/structured 200 each. External 1120 remain quarantined. Candidate sources included OpenR1-Math, CodeAlpaca, SWE-Gym, Tulu, xLAM, OpenMathReasoning, StarCoder and Magicoder families; source metadata is not license clearance. Preserve independent test data outside training. Proposed 60k acquisition is conditional on quality, provenance and rights, not a completed dataset.

## CPU execution ledger

| Batch | Blocks | Last confirmed version | Evidence |
|---|---|---:|---|
| C001 | C001–005 | 7 | Historical archive and 902 GPU blobs checked; partial scoring/fixture contracts. |
| C002 | C006–010 | 12 | Quality gates/runtime/admission/registry review. |
| C003 | C011–014 | 16 | Math failure audit, 164 code candidates, repo source inspection. |
| C004 | C015–040 | 42 | 26 blocks, 65 reference fixtures; contracts, quotas, privacy, retrieval, restart. |
| C005 | C041 | 43 | Adapter candidate review; V44 failed readback. |
| C005a | recovery | — | V44 mismatch, stopped; not a verified version. |
| C005b | C042–043 | 46 | Verified V43 recovery and single-envelope transport migration. |
| C006 | C044–045 | 48 | 39/39 native adapter/loopback tests actual Kaggle replay. |
| C007 | C046–058 | 61 | 85 new + 39 regression tests, service candidate. |
| C008 | C059–067 | 70 | 960/960 pilot lengths, 356/356 baseline lengths; 2400 original rows audited, zero over-limit/control rows; no token-ID/gradient parity proof. |
| C009 | C068–070 | 73 | 22 authored evaluator fixtures; 100 sealed candidates, 48 reference controls; no actual isolation or execution. |
| C010 | C071–077 | 80 | 50 new + 39 regression tests; durable workflow review candidate. |
| C011 | C078–096 | 99 | 9,395,520 lexical comparisons (two views); 531,117 retrieval scores; assets verified; zero CPU generations because bitsandbytes missing. |
| C012 | C097–109 | 112 | NF4 repaired; 72/960 CPU responses, ~0.074 tok/s, 0/40 strict math on incomplete reduced-cap experiment. V112 Kaggle and private HF readback verified. |

C011 retrieval (237 known-source snippet queries, 747 chunks, 154 documents): source Recall@5 word 59.92%, char 68.78%, hybrid 65.82%; Recall@10 72.15%, 75.95%, 75.95%. Overlapping source snippets can leak query text; not independent semantic RAG. C011 failure records are valid saved evidence, not successful inference. C012 CPU outputs are separate from frozen GPU evaluation.

Full raw reports, archive hashes, exact runners and model identities are retained in authorized private backup/handoff, not here.
