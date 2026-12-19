# ADR-0001: Run Ollama natively on macOS
 
- **Status:** Accepted
- **Date:** 2026-12-15
- **Milestone:** M1
- **Requirements:** FR2, NFR1, NFR2
 
## Context
No Metal GPU in Docker on Mac(Docker on MacOS runs containers in a linux VM, and metal can't be passed through, so containers fall back to CPU) which means that having ollama run on Docker would be much slower which is not ideal as we want to benchmark the system. Constraining NFR1(the project should be startable with "docker Compose up").

 
## Options considered
1. **Option A** — Run Ollama in Compose. Pro: this satisfies NFR1 Con: runs on cpu only leading to latency increase, preventing us from benchmarking this provider's latency
2. **Option B** — Native Ollama on mac, and the gateway in Compose reaches it. Pro: Fast, no latency bottleneck Con: adds a prerequisite to the quickstart intended by NFR1
3. **Option C** - Combine A and B, B by default plus an optional Compose profile. Pro: satisfies NFR1 and solves latency bottleneck Con: two paths to test and document, and a different OLLAMA_BASE_URL for each (host.docker.internal vs ollama).

## Decision
We will run Ollama natively on Mac by default(B) and add an optional Compose profile for a CPU-only container(A) in M4, because we need realistic latency for benchmarks while keeping a one-command path for machines without Ollama.
 
## Consequences
- **Good:** (1) Ollama provider maintains required latency (2) non-Mac or no-GPU users still get a one-command path (M4).
- **Bad:** (1) Need to add a prerequisite in quickstart to install ollama and pull the model and (2) /readyz must detect when ollama is missing instead of the gateway crashing  (3) Keep ollama on cpu numbers out of benchmarks
- **Revisit when:** v0.2. On a linux GPU host, containers can use the GPU, and vLLM replaces ollama there anyway.