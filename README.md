# Adaptive Hardware Prefetcher
## Motivation
While working on cache architectures, I spent time exploring what happens after a cache miss. I wanted to investigate the opposite question: can hardware anticipate a request before the CPU needs it, and recognize when its predictions are doing more harm than good?
## Problem statement
Prefetching can hide latency but consumes bandwidth, miss-tracking entries and cache capacity. This project compares demand-only, next-line, stride and adaptive policies under identical synthetic traces.
## Architecture
```mermaid
flowchart LR
 T[Timed memory trace] --> C[Set associative cache]
 T --> P[PC stride predictor]
 P --> A[Feedback controller]
 A --> Q[Admission and MSHRs]
 C --> Q
 Q --> M[Serialized memory link]
 M --> C
 C --> F[Useful late unused counters]
 F --> A
```
Educational trace-driven model, not a full CPU simulator.
