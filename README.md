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

## Quick start
```sh
git clone https://github.com/Skanda-Mandya-Kumar/Adaptive_Hardware_Prefetcher.git
cd Adaptive_Hardware_Prefetcher
python3 python/evaluate.py --count 1000 > results.csv
python3 python/visualize.py results.csv > results.svg
python3 -m unittest discover -s python -v
cmake -S . -B build
cmake --build build
ctest --test-dir build --output-on-failure
./build/simulator
iverilog -g2012 -s tb_stride -o /tmp/stride rtl/stride_prefetcher.sv rtl/tb_stride.sv
vvp /tmp/stride
```
## Default model
| Parameter | Value |
|---|---|
| Cache | 64 sets, 4 ways, 64-byte lines (16 KiB) |
| Replacement | LRU, prefetch fills at LRU |
| Memory latency | 80 cycles after transfer |
| Transfer interval | 4 cycles per line |
| MSHRs | 16, 4 reserved for demand |
| Stride table | 64 tagged entries |
| Adaptive window | 128 demand accesses |
| Degree and distance | 1–8 |
## Worked example
For byte addresses 0x1000, 0x1040, 0x1080 from one PC, the line deltas are +1 and +1. The stride predictor can propose 0x10c0 and 0x1100. A cold demand request at cycle zero completes at cycle 84 in an otherwise idle model. These are analytical examples, not measured performance.
## Implemented components
C++ and Python integrate demand-only, next-line, stride and adaptive stride. Python generates six synthetic workloads, CSV comparisons and SVG plots. Standalone Python modules provide Markov, delta, spatial, offset learning, CSV trace import and a shadow-cache pollution estimator. RTL includes single-stream stride, confidence, adaptive control and duplicate-filtered queue; only stride has a testbench.
## Metrics
Accuracy = timely useful / issued. Coverage = (baseline misses - policy misses) / baseline misses. Traffic overhead compares issued line requests with baseline. Late and unused counts are separate. No IPC or MPKI claims without retired-instruction information.
## Documentation
- [Performance model](docs/performance_model.md)
- [Algorithms and tradeoffs](docs/algorithms.md)
- [Interview preparation](docs/interview_questions.md)
## Limitations
Single cache level, blocking demand stream, fixed memory latency, no real DRAM arbitration or multicore coherence. Advanced predictors, trace importer and shadow pollution estimator are not integrated into the evaluation CLI. Adaptive feedback is heuristic and does not select algorithms dynamically. RTL is standalone, not integrated with a CPU. Tests and CI are provided but successful execution, synthesis and hardware validation have not been independently confirmed. No measured performance results are claimed.
