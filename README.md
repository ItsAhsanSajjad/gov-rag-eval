# gov-rag-eval

![Python](https://img.shields.io/badge/python-3.10+-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?logo=fastapi)
![License](https://img.shields.io/badge/license-MIT-green)
![CI](https://github.com/USERNAME/gov-rag-eval/actions/workflows/ci.yml/badge.svg)

**Production-grade evaluation framework for Retrieval-Augmented Generation
(RAG) pipelines on sensitive government documents with built-in PII redaction
and compliance logging.**

## Architecture

```mermaid
flowchart LR
    Client -->|POST /evaluate| API[FastAPI Gateway]
    API --> Redactor[PII Redactor]
    Redactor --> Engine[Retrieval Engine]
    Engine --> VectorDB[(Vector Store)]
    Engine --> LLM[LLM Provider]
    API --> AuditLog[(Audit Log)]
```

## Quick Start

```bash
pip install -e ".[dev]"
pytest -v
uvicorn src.api.main:app --reload
```

## Docker

```bash
docker compose up --build
curl http://localhost:8000/health
```

## Threat Model

| Threat | Mitigation |
|---|---|
| PII leakage in prompts | `PiiRedactor` strips entities before LLM call |
| Prompt injection | Input length limits + allow-list filtering |
| Dependency supply chain | Pinned deps, CodeQL scanning, Dependabot |
| Unauthorized access | API-key middleware (production) |

## Project Structure

```
src/
├── api/          # FastAPI application & routes
├── retrieval/    # Vector search engine
└── privacy/      # PII redaction pipeline
tests/            # Unit & integration tests
k8s/              # Kubernetes manifests
docs/adr/         # Architecture Decision Records
```

## License

MIT — see [LICENSE](LICENSE).
