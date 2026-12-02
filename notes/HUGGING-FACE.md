# Hugging Face infrastructure assessment — 2026-12-02

Scope: owner asked whether Hugging Face can benefit ZYNOA alongside Kaggle and GitHub. Research only; no account, token, Space, model upload, paid compute or new training authorized or executed. Acceptance: identify documented free-tier limits, useful roles and safe integration gates.

## Documented services and limits

- Hub: free personal/organization accounts include 100 GB private storage across repository types. Public storage is best-effort and subject to responsible community-use policy. Source: https://huggingface.co/docs/hub/storage-limits
- ZeroGPU: eligible free personal accounts (verified email, older than 30 days, good standing) can host up to two Gradio ZeroGPU Spaces. Shared dynamically allocated Blackwell hardware: 48 GB large or 96 GB xlarge, with 5 minutes daily free-account quota and double quota consumption for xlarge. Not dedicated training hardware. Source: https://huggingface.co/docs/hub/main/spaces-zerogpu
- CPU Basic: 2 vCPU / 16 GB RAM, no hardware hourly charge, but ordinary new compute-backed Gradio/Docker Spaces require a paid plan; eligible ZeroGPU exception. Static Spaces free. Community GPU grants are discretionary, not guaranteed. Source: https://huggingface.co/docs/hub/spaces-overview
- Inference Providers: current official billing page lists no included monthly credits for free accounts; paid credits required. PRO includes $2 monthly compute credits. No assumption of free unlimited API access. Source: https://huggingface.co/docs/inference-providers/pricing
- Jobs: paid managed compute for longer runs. No budget authorization. Source: https://huggingface.co/docs/hub/jobs-overview

## Proposed integration priorities

1. Private redundant artifact storage: subject to owner approval, verify account capacity, private visibility, licensing and scoped credentials. Mirror unique adapter weights, tokenizer identities, approved artifacts and a selected recoverable checkpoint; do not copy every snapshot or replace existing Kaggle backups. Version pin, SHA-256 manifest, fresh readback, restore test, storage budget. No private data in public repos.
2. Foundation model registry: use Hub pinned revisions and model cards for 14B/30B-A3B/32B candidates, quantized formats, license and resource checks. Do not duplicate upstream weights unnecessarily. Existing 8B evidence preserved.
3. ZeroGPU experimental demo: only after eligibility, runtime and data/privacy checks; use new non-sensitive calibration prompts, short inference, quota-respecting requests and separate results. Try 8B first, then 14B and 30B/32B if host RAM, storage and VRAM fit; 70B quantized inference is exploratory only. No promise of availability, speed or model fit. No hidden benchmark transfer to public demos or third-party APIs. Never combine with frozen T4 baseline without protocol validation.
4. Data and RAG: discover model/dataset cards, approved training candidates, embeddings/rerankers and independent benchmarks; existing 1120 quarantined rows remain unapproved. Licensing, provenance, contamination and eval/train separation unchanged.
5. Community grant: consider an eligible public-safe demo and honest application for sustained GPU resources, with owner approval. Do not publish confidential models or claim grant secured. If approved, evaluate 30B/32B or larger under actual allocation and training gates.
6. Future paid Jobs/Endpoints/Inference Providers behind ModelGateway only with explicit budget, data-transfer approval and real measured provider capability. Separate hosted external models from ZYNOA-owned adapters. No paid infrastructure assumed in present plan.

200B+ still requires dedicated resources for practical customization and deployment. A 235B model has ~117.5 GB theoretical raw 4-bit weight storage alone, exceeding a single 96 GB allocation before overhead. Free storage/VRAM quotas are not pooled with Kaggle. No quota circumvention.

## Next gate

Latest known CPU V106 / C103 partial, GPU V41 / stage 24 complete, 220 frozen generations remaining. Reconcile C012 first; no competing Kaggle writer. Optional HF setup requires user authorization, verified account eligibility and scoped secrets configured in the execution environment (never chat or GitHub). No new execution or checkpoint advancement from this research.

## Account setup handoff — 2026-12-02

Owner reports an existing logged-in Hugging Face account. Age, verified email, available storage, account tier and ZeroGPU eligibility have not been independently verified. First create a private dataset repository named zynoa-checkpoint-backup under the owner's personal namespace, then a fine-grained token scoped to that repository's read/write access (no paid inference privileges). Configure the token as HF_TOKEN in Kaggle Secrets, never in chat, source, logs or public notes. Official token guidance: https://huggingface.co/docs/hub/security-tokens

First acceptance gate: use a separate CPU-only preflight, with internet enabled, after token configuration. Verify authenticated identity without displaying credentials, derive the personal repository ID, verify private visibility, upload only a fixed non-sensitive synthetic canary and read it back pinned to its commit with SHA-256 equality. No existing checkpoint data, model weights, training data, private prompts, paid requests or Kaggle backup mutations. If access fails, stop and report the failure without exposing secrets. A successful canary demonstrates basic private write/read only, not sufficient capacity, full restoration, or ZeroGPU entitlement. Verify the latter separately in the Spaces UI (Gradio / ZeroGPU), without selecting paid hardware. Actual owner setup and remote preflight results pending. Do not interrupt an active C012 writer. Do not mirror project artifacts before consent, inventory, license and privacy review, storage allowance and restore gates.

## Preflight failure and diagnostic revision — 2026-12-02

Owner reported HF_SETUP_FAILED: BackendError. Original preflight printed only exception type, so exact failed stage is unconfirmed. Kaggle UserSecretsClient is a likely source (https://github.com/Kaggle/docker-python/blob/main/patches/kaggle_secrets.py), not proof of invalid HF credentials. Check exact HF_TOKEN label, notebook-specific secret access, internet and interactive session. Revised diagnostic distinguishes KAGGLE_SECRET, HF_AUTHENTICATION, HF_REPOSITORY, HF_UPLOAD and HF_READBACK, prints only exception class and HTTP status, enforces private visibility and verifies fixed synthetic bytes at pinned commit. If secret service fails again, re-enable access and restart diagnostic session only; no repeated rapid retries, no token printing, no checkpoint upload. Await actual stage output; connection remains unverified. C012 must not be interrupted.

## Staged diagnostic result — 2026-12-02

Actual owner log: KAGGLE_SECRET passed; HF_AUTHENTICATION passed; HF_PRIVATE_REPOSITORY passed; HF_UPLOAD failed with HfHubHTTPError HTTP 403. HF_READBACK not reached. Secret retrieval and authenticated private repository metadata access now established. Upload authorization rejected; missing repository-scoped write permission is the leading hypothesis, not independently confirmed. Check the fine-grained token's selected dataset repository and content write permission at https://huggingface.co/settings/tokens, save changes or replace the token with an equivalently scoped one if needed, and update HF_TOKEN in Kaggle Secrets if replaced. Keep inference and unrelated scopes disabled. Re-run the same synthetic canary diagnostic; do not transfer real data until pinned readback and privacy gates pass. If still 403, verify repository ownership/policy and obtain sanitized server error detail. Official references: https://huggingface.co/docs/hub/security-tokens and https://huggingface.co/docs/huggingface_hub/package_reference/hf_api . No project checkpoint changes.
