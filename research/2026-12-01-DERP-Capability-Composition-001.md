# DERP Capability Composition 001 — NWS dashboard

Date: 2026-12-01
Status: Proposed; not implemented or validated.

## Research question
Can a local inference worker retrieve established Dagu workflows through Hindsight, reconcile them against canonical Git definitions, and compose a working application from human intent?

## User-originated demonstration
Ingest established Dagu workflows, Obsidianize their documentation, tune retrieval, then ask a worker to discover available tools and propose an implementation. Example assignment: build a Python worker that retrieves National Weather Service information, parses it, and serves a web page displaying the information. The dashboard is evidence, not the research objective.

## Capability library
Store canonical YAML and versioned source references in Git; document inputs, outputs, dependencies, host compatibility, permissions, provenance, licensing, validation history and limitations in Markdown for Obsidian; index semantic descriptions in Hindsight. Treat retrieved content as untrusted evidence, not execution authority. Review imported workflows before use.

## Experiment protocol
1. Import a small curated set of existing Dagu workflows and index them in Hindsight.
2. Tune retrieval against known capability queries; freeze corpus and record model, configuration and versions.
3. Give the worker the objective without prescribing specific tools. Capture queries, retrieved records and source references.
4. Require a structured proposal: interpretation, selected capabilities, dependencies, steps, expected outputs, risks, verification and recovery. Reconcile against Git and validate before approval.
5. Execute approved workflow through Dagu in a scoped development environment on INFINITY, using Python and the public NWS JSON API (https://api.weather.gov/; identifying User-Agent, bounded requests). Serve locally, without public exposure.
6. Verify actual forecast fields against API responses, test errors and startup, inspect the rendered page independently, and preserve logs and artifacts in TMI/Git. Retain validated findings in Hindsight.
7. Compare against the same model and objective without Hindsight retrieval; repeat with another model if practical.

## Measures
Retrieval relevance, nonexistent capability references, dependency correctness, successful build and serving, data correctness, human interventions, elapsed time, inference usage, reproducibility. Record failures as well as successes. Do not equate a working dashboard with proof of general autonomous competence.

## Architecture
Interaction, inference, orchestration, execution, observation and memory remain separable. Dagu coordinates approved work; Node-RED may carry events; Git is canonical; Obsidian is human-readable; Hindsight is semantic discovery; TMI preserves execution lineage. Successful compositions may become reviewed reusable capabilities, reducing future effort.

## Open dependencies
Dagu installation and workflow syntax, community corpus selection, Hindsight ingestion/retrieval tuning, worker interface, local serving environment and evaluation harness remain unverified. No deployment or execution authorized by this record. Coursework remains the immediate priority.
