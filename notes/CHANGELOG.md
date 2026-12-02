# Decision and execution log

Entries are chronological. Detailed historical metrics are in RESEARCH-HISTORY.md; current state controls continuation.

## 2026-11-29 to 2026-12-01 — Foundation and GPU research
- Recovered original 8B foundation and V001/V002; trained independent V003 and V004 pilot adapters. Completed 24 GPU research stages. V005 preflight only, no actual optimizer updates.
- GPU Stage25 paused at 356/576 frozen baseline responses; V41 audited. R024b delivered to resume remaining 220, actual dual GPU run unverified.
- CPU C001–C007: archive checks, partial scoring, source inspection, reference implementation, private backup transport repair (V44 rejected), loopback and service candidates. V61 / 58 reports confirmed.

## 2026-12-01 — C008–C011
- C008: V70 / 67; pilot token length 960/960, prompt length 356/356, 2400 original rows audited. No training clearance.
- C009: V73 / 70; 22 evaluator fixtures, 100 eligible candidate jobs, 48 reference controls sealed. Actual isolation and execution pending.
- C010: V80 / 77; 50 new +39 regression workflow tests passed on Kaggle, reference implementation only.
- Owner feedback: batches too small for available CPU/RAM; consolidate meaningful independent workloads rather than inflate report count.
- C011: V99 / 96; 9,395,520 similarity comparisons, 531,117 retrieval scores; character retrieval best in known-source benchmark. CPU inference blocked because bitsandbytes missing. All 19 reports saved, not 19 successful research objectives.

## 2026-12-02 — C012 partial and scaling
- C012 dependency repaired with isolated bitsandbytes 0.50.2; NF4 smoke and exact 8B/adapter loads successful. V106 / 103 reports; 21 actual CPU responses (4/4/4/4/5); pilot time ~3h18m. Extended C104–C109 and final marker not supplied. No new GPU generation, training or deployment evidenced. Latest user reported long-running session.
- Decision: pursue model-agnostic scaling, 14B next practical candidate, 30B-A3B ambitious target, 32B dense experimental inference, 200B+ future infrastructure. Preserve 8B evidence, retrain incompatible adapters, benchmark separately. Kaggle + GitHub only for near-term plan; no paid infrastructure assumed.
- Owner designated this repository as permanent ZYNOA notes destination, linked to wpessential/zynoa. This repository is public; publish summary only, retain full private recovery evidence separately. Application URL returned 404 through connector; no application changes made.
- Next action: reconcile actual C012 final/partial log; no competing writer. Then performance calibration and conditional scaling research; resume frozen GPU baseline once quota available.

## Template for future entries

Date/time (timezone), batch/stage, source evidence identity (public-safe), parent and actual verified version, checkpoint/report count, planned vs actual work, model/runtime, test scope/results, failures or blockers, private backup verification status, repository changes/approval status, next actionable checkpoint and decision. Never record secrets or hidden test material here.
