# Platform architecture and implementation status

## Product direction

ZYNOA is a hybrid multi-tenant AI workspace with six studios: Coding, Design, Research, Images, Audio and Video. Project OS, bounded agents, knowledge/retrieval, tools, workspace/ecosystem and business functions surround the model layer. Native models and approved market providers coexist behind a provider-neutral ModelGateway. No native image, audio or video model has been trained.

Historical approved stack: Next.js, TypeScript, Tailwind/shadcn; Fastify, Temporal, Drizzle, PostgreSQL/pgvector; Tauri/Expo; pnpm/Turborepo. ADR-007 historically specifies an owned gateway over provider SDKs (Vercel AI SDK inside adapters) and DB registry. Recheck current application repository before integration.

## Layer responsibilities

- Model registry: foundation/revision, adapter lineage, tokenizer/template, dense/MoE topology, total and active parameters, supported modalities/context/quantization, runtime, capability, resource budget and approval state.
- Gateway: provider-neutral requests/results; routing, explicit model selection, durable idempotency, usage metering, cost handling, retry/fallback permissions and deadlines. Local-only data must never fall back externally without authorization.
- Native inference: reference Transformers runtime first; optimize with compatible backends after measured quality/latency parity; actual streaming, cancellation, context admission, batching and restart pending.
- Agents/workflow: typed tools, tenant permission checks, approval-bound side effects, bounded multi-step plans, durable state, worker leases/fencing, audit, recovery and independent review.
- Knowledge: tenant-scoped indexing, retrieval, citation integrity, independent query evaluation, embeddings/vector DB as specified.
- Studio interfaces: shared gateway and workspace capabilities; each modality has separate models and evaluation, not a claim of native multimodal capability.

## Existing implementation evidence

C004 65 fixture checks across validation, HTTP, streaming/cancel contracts, bounded concurrency, registry, retries, idempotency, accounting, tools, permission, workflows, tenant isolation, privacy, retrieval and restart.

C005 native adapter candidate (27 local tests); C006 real loopback HTTP fixture (12 additional, total 39 actual replay). Existing interface at historical inspected source was ProviderAdapter.complete({model,messages,maxOutputTokens?,temperature?}) returning text, usage, model and optional incomplete usage. Current implementation must be checked rather than assumed.

C007 local service review candidate: registry, SQLite admission/quota/idempotency ledger, bounded queue, engine interface, cooperative cancel, stream framing, permissions, bounded agent workflow, tenant lexical retrieval, restart; 85 new plus 39 regression tests. No live model serving.

C010 extends workflow candidate with durable workflow state, approval binding, worker leases, duplicate protection, audit/recovery and ModelGateway bridge. 50 new + 39 regression tests. SQLite is a reference store, not the intended distributed production DB. No actual external provider/side-effect calls.

## Governance and integration boundaries

Historical project uses ANPOS 1.4.0 as integrated child project. Read actual AGENTS, manifest, work state, specs/ADRs and trust policy before application writes. Verify identity, typed handoff, claim, lease and supervisor fencing. Without authorization remain read-only or prepare review candidates. No direct application main changes or deployments without applicable approvals and independent review.

The owner confirmed Vertex-Systems-Network/zynoa as canonical on 2026-12-02. Authenticated GitHub access and active ANPOS identity verified; main HEAD e6f1066917285337fccd2bfc36d43d2e62bb529e. Prior wpessential/zynoa designation superseded. Access does not itself establish agent write authorization or runtime connectivity. CPU candidate packages have not been merged into application source by these runners. Production DB/auth, distributed fencing, full build, actual provider integration, security review and release approval remain pending.


Local native provider candidate prepared against inspected current gateway contract, 18/18 real loopback HTTP fixture tests; no actual model server or app merge. See current state for limits and integration gates.
