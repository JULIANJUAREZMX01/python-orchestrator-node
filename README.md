# python-orchestrator-node

Modular Python orchestrator with multi-format audit capabilities, social listening, and Rust/WASM migration analysis.

**NOT a replacement** — complements NANOBOT/CATALYST ecosystem.

## Architecture

```
┌─────────────────────────────────────────────┐
│    REST API Orchestrator Hub (FastAPI)      │
├─────────────────────────────────────────────┤
│  tool_registry.yaml  │  audit_profiles.yaml │
├─────────────────────────────────────────────┤
│  audit_modules/                             │
│  ├─ architecture_audit.py (imports, deps)   │
│  ├─ dependency_audit.py (versions, locks)   │
│  ├─ security_audit.py (vulns, CVE)          │
│  └─ performance_audit.py (metrics, profil)  │
├─────────────────────────────────────────────┤
│  listeners/                                 │
│  └─ social_listener.py (Twitter, Slack...)  │
├─────────────────────────────────────────────┤
│  analyzers/                                 │
│  └─ wasm_migration.py (Rust→WASM refs)     │
├─────────────────────────────────────────────┤
│  reporters/                                 │
│  ├─ json_reporter.py                        │
│  ├─ html_reporter.py                        │
│  ├─ pdf_reporter.py                         │
│  └─ markdown_reporter.py                    │
└─────────────────────────────────────────────┘
```

## Features

- **4 Audit Types**: Architecture, Dependencies, Security, Performance
- **Social Listening**: Real-time event stream from Twitter, Slack, GitHub
- **Rust/WASM Analysis**: Detects migration opportunities
- **Multi-Format Reports**: JSON, HTML, PDF, Markdown
- **Full Isolation**: Runs independently from NANOBOT/CATALYST
- **Async-First**: Event-driven architecture

## Quick Start

```bash
pip install poetry
poetry install
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8010
```

## Configuration

Edit `tool_registry.yaml` and `audit_profiles.yaml` to customize audits, event sources, and report formats.

## kynicOS Integration

Part of **kynicOS v2.2** Layer 3 (Tools/Listeners). Routes events to Layer 2 (NANOBOT) when needed.

---

**Created**: 2026-02-22
**Status**: Scaffold phase
**Maintainer**: QUINTANA (Julián Alexander Juárez Alvarado)
