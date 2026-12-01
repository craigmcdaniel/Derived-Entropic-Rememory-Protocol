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
