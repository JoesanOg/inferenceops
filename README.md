# InferenceOps

A cost-aware, multi-provider LLM gateway with SRE depth: one OpenAI-compatible API in front of frontier providers (OpenAI, Anthropic, Gemini) and self-hosted models, with routing, fallback, cost tracking and full observability.

> **Status:** v0.1 in progress — M0 (repo setup). See [Roadmap](#roadmap).

## Why
_TODO: 2–3 sentences. What problem this solves (provider lock-in, outages, cost visibility) and what it demonstrates (ops depth: SLOs, measurements, drills)._

## Architecture
_TODO (M1): diagram — client → gateway (router, fallback, cost) → provider adapters → backends; Prometheus/Grafana alongside._

## Quickstart
```bash
git clone <repo-url> && cd inferenceops
cp .env.example .env   # add your provider keys
docker compose up
```
_TODO (M1): example `curl` request and expected response._

## Configuration
_TODO: what lives in `.env` (secrets) vs the committed config file (backends, pricing, timeouts, routes)._

## Observability
_TODO (M2): Grafana URL, dashboard screenshot, key metrics._

## SLOs
| SLO | Target | Measured |
|-----|--------|----------|
| Availability | _TBD_ | — |
| p95 latency | _TBD_ | — |
| Time to fall back | _TBD_ | — |

## Benchmarks
_TODO (M4): k6 results — latency, throughput, cost per provider._

## Tech stack
| Choice | Why |
|--------|-----|
| Python 3.15 + uv | _one line_ |
| ruff | _one line_ |
| pytest | _one line_ |
| FastAPI | _one line_ |

## Development
```bash
uv sync
uv run pytest
uv run ruff check .
```

## Decision records
Major decisions are recorded in [`docs/adr/`](docs/adr/).
| # | Decision | Status |
|---|----------|--------|
| — | _none yet_ | — |

## Roadmap
- [ ] **M0** Repo setup
- [ ] **M1** Gateway → Ollama + 1 frontier provider, `/healthz`, `/readyz`
- [ ] **M2** Prometheus + Grafana per provider
- [ ] **M3** Routing, fallback, cost, more providers
- [ ] **M4** Tests, CI, SLOs, load test → **v0.1**
- Later: v0.2 Cloud (Terraform, k3s, vLLM) · v0.3 Benchmarks · v0.4 Reliability · v0.5 Smart routing

## License
MIT — see [LICENSE](LICENSE).
