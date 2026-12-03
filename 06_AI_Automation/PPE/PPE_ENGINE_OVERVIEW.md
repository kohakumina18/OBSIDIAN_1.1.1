---
type: architecture
title: PPE Engine Overview
engine_version: "2.0.0"
---
# PPJ Project Provisioning Engine (PPE) V2.0 - Overview, Architecture, Governance, Agent Guide

Principle: agents spend tokens on business judgement; deterministic code does registration, document generation, synchronization, validation and indexing. Offline, standard library + PyYAML, no LLM calls inside the engine.

## Architecture

| Layer | Module (`scripts/ppe/`) | What it does |
| --- | --- | --- |
| Source ingestion | `sow_parser.py`, `config/parser_profiles.yaml` | Markdown tables + ID headings -> records with source path, section, line, SHA-256; context-aware ID classification (D01 = decision vs question group); unresolved tables listed, never dropped |
| Canonical data | `facts.py` | `<workspace>/.ppe/facts.json`; duplicates and cross-source conflicts recorded, first (authoritative) source wins |
| Cache | `facts.py` | `.ppe/cache/facts/<sha256(source+parser+schema+profile)>.json`, 200-entry limit; never authoritative |
| Manifest | `manifest.py` | Schema 2.0 validation, defaults, code derivation, domain / alias conflict detection |
| Provisioning | `onboard.py`, `portfolio.py`, `render.py` | Runs the existing `register_ppj_project.py` and `new_ppj_project_task.py` as transaction steps, then minimal-diff adapters: snapshot JSON/MD, alias map, naming dictionary, domain matrix, Executive Board card + counters, Portfolio / Domain view cards, Roadmap line, Decision Log row + note, Process Map entry; managed document blocks |
| Incremental updates | `events.py` | 16 event types, idempotent ids, evidence guards, per-type artifact map, append-only `<workspace>/.ppe/events.jsonl` |
| Index | `index.py` | Rebuildable SQLite `.ppe/index/ppe_index.sqlite` (projects, aliases, artifacts, records, open items); stale detection |
| Context | `context.py` | Packets L0-L4 by purpose, with exclusions and retrieval hints |
| Governance | `txn.py`, `validate.py` | Transactions with journal, locks, revision recheck, backups and safe rollback; project-scoped validation |
| Observability | `core.Run`, `telemetry.py`, `bench.py` | `.ppe/logs/runs.jsonl`, measured transcript token usage, benchmark BM-01..BM-12 |
| Adoption | `adopt.py` | Attach facts/state/checkpoint to an existing project without touching human documents |

Entry point `scripts/ppj_engine.py`; wrappers `onboard_ppj_project.py`, `update_ppj_project.py`, `validate_ppj_project.py`, `query_ppj_project.py`.

## Data ownership

| Data | Location | Tracked in git | Authority |
| --- | --- | --- | --- |
| Portfolio state | snapshot JSON (unchanged role) | yes | source of truth |
| Project facts / state / checkpoint / event history | `<workspace>/.ppe/` | yes | facts derive from sources; state from events |
| Managed document blocks | between `<!-- PPE:BEGIN name sha=... -->` markers | yes | generated; a hash mismatch = manual edit -> left alone, reported |
| Cache, index, logs, locks, transaction journals + backups | `/.ppe/` | no (git-ignored) | rebuildable / machine-local |

## Safety model

- Transaction: plan -> stage -> lock -> recheck revisions -> backup -> atomic per-file write -> verify -> validate -> commit; any failure rolls back.
- Rollback restores or removes a file only if it still holds the bytes the transaction left; later edits are reported as skipped.
- Locks: `/.ppe/locks/registry.lock` with pid/host/time; stale locks (dead pid on this host, or > 30 min) are recovered. A lock does not protect against another machine or git pull - revision rechecks abort instead of overwriting.
- Existing human documents are never edited. Files created in the same transaction by the registration script are filled; all later changes go through managed blocks only.
- Fixed at the source in existing scripts: per-project "Last Workspace Sync" (was re-stamped on every project), repeated "Task priority normalized" warnings collapsed, generator links to the Board without `.canvas`, folder links, and links to documents a lifecycle does not create.

## Agent guide

Routing for every agent is in `AGENTS.md` (section "PPJ Project Provisioning Engine"). Claude Code skills: `.claude/skills/ppj-project-onboarding`, `.claude/skills/ppj-project-update`. Codex reads `AGENTS.md`. Both call the same CLI; no vendor-specific logic.

Token rules: resolve identity with `query` (never scan), load the smallest context level, write only a manifest or an event, use `--json` output, read detail reports from `/.ppe/logs/` only when a check fails.

## Known limits

- Parser handles Markdown tables and ID headings. Prose-only requirements, Word/PDF/Excel sources and multi-line table cells are not extracted; they appear as unresolved sections for targeted agent reading.
- Executive summary counters are incremented, not recomputed (they were already inconsistent with the snapshot before PPE).
- Stage moves other than closure belong to card geometry (watcher), not events.
- Codex usage logs are not parsed (format not available on this machine).

Related: [[PPE_QUICK_START]] · [[PPE_SPEC]] · [[PPE_BENCHMARK_REPORT]] · [[PPE_IMPLEMENTATION_REPORT]] · [[PPE_CHANGELOG]]
