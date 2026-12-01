# Hosted telemetry prototype — 2026-12-01

Status: proposed; not implemented or benchmarked.

## Priority
Finish AWS Module 14 Implementing Serverless Architecture guided walkthrough and outstanding AWS work first. Then pivot to prototype.

## User-originated concept
Privately hosted self-service telemetry analytics: upload a time-series file for Grafana or an educational PCAP for automated parsing and interactive Kibana exploration. Potential CITS 290 classroom pilot: classmates upload their own approved captures and explore results during a short session, subject to instructor approval.

## Proposed MVP
Flask upload/status interface, offline Zeek parsing, Elasticsearch ingestion, reusable Kibana dashboard. Develop LAN-only on existing infrastructure, proposed G:\ChatOps on INFINITY. Verify CHARON Elasticsearch/Kibana health first. Use synthetic or approved educational data. Enforce authenticated dataset isolation, sandboxed processing, upload and concurrency limits, expiration and deletion, and no access to underlying infrastructure. Validate isolation before external access. No AI inference required. Dagu/Node-RED integration deferred until core workflow works.

Acceptance: upload a PCAP, observe processing, explore private dashboard. Measure end-to-end latency, concurrent uploads, errors and cleanup; ten-minute classroom session feasibility is a hypothesis, not verified.

## Commercial hypothesis
Hosted telemetry dashboards as a standalone service, later optional private AI subscriptions, managed context and knowledge storage, consulting and managed automation. Validate demand, operating costs, licensing, privacy, support and connectivity before commercial deployment. No hardware purchase or financing commitment. Earlier pricing and development estimates are illustrative only.

## Operational boundary
Desktop Commander reserved for explicitly requested mobile/watch execution for now; desktop collaboration remains manual, ask if device uncertain. This is a behavioral convention, not an enforced device restriction.

## Proposed extension — provenance-aware workflow lifecycle and reconstruction (2026-12-01)
Status: concept/design determination only; not implemented, tested, or integrated.

### User-originated idea and progression
1. Use Remote Desktop Commander as an explicitly authorized launch mechanism for Docker images containing self-contained workflows, then hand execution back to a local lifecycle controller.
2. Track and source the metadata for each workflow execution, retaining its provenance and lifecycle evidence after the disposable container exits.
3. Use the retained metadata to **recreate the process**, not merely describe its outcome. This makes execution records potential reconstruction recipes.

### Assistant expansion — proposed architecture
Authorized request → Desktop Commander handoff → Dagu or equivalent local orchestration → constrained ephemeral Docker worker → persistent results and execution manifest → reconciliation and optional replay. The orchestration layer, not ChatGPT, owns job state, retries, deadlines, cleanup, and notification. No polling by repeated ChatGPT calls is required.

Use a durable unique run ID across workflow state, container logs, Elasticsearch/Grafana telemetry, TMI lineage, and any Hindsight summaries. Record requester/authorization, workflow identifier and version, Git commit, image digest, command/arguments, configuration and dependency versions, host/runtime, resource constraints, input/output artifact references and hashes, start/end timestamps, exit status, error details, and evidence locations. Preserve secret *references* rather than secret values. Distinguish requested action, observed execution, and supported conclusion.

### Reconstruction modes
- **Replay:** Attempt to rerun with the original workflow definition, image, configuration, inputs, and relevant external state.
- **Reproduction/comparison:** Execute under a changed image or environment and compare output and performance with the historical run.
- **Simulation:** Reconstruct the historical sequence from recorded events without executing its original side effects.

A manifest by itself cannot guarantee replay. Original input artifacts, pinned images, accessible dependencies, permissions, external services/state, and nondeterministic inputs may be missing or changed. Mark replayability as verified, partial, or unavailable based on evidence rather than inference; record differences and their causes. Compare artifact hashes where deterministic, and use semantic or tolerance-based checks where outputs are nondeterministic. Keep immutable historical manifests and issue a new run ID linked to the parent for each reconstruction.

### PCAP prototype application
An approved PCAP upload becomes a job whose Zeek parser image and input hash are recorded. After the ephemeral worker exits, a future job can rerun the original parser version or compare against a newer one; indexed outputs and analysis differences remain attributable to their originating runs. Use isolated execution, bounded resources, network restrictions, dataset authorization, and retention policies; containers alone are not a complete security boundary for untrusted files.

### Implementation boundary / backlog
This extension is **deferred** until AWS Module 14 and the basic PCAP upload → Zeek → Elasticsearch → Kibana MVP are functioning. Do not treat the orchestration, manifest schema, TMI integration, or replay as completed. Prototype later with a harmless deterministic worker and a test that deletes its container, then reconstructs from preserved artifacts and manifest.
