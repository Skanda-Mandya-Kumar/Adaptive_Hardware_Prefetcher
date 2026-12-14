# Interview preparation
1. Why can prefetching decrease IPC despite high accuracy? Bandwidth, pollution, queue pressure and lateness.
2. Degree versus distance? Number of requests versus lookahead.
3. Why reserve MSHRs? Prevent speculative requests from exhausting demand resources.
4. Why use PC tags? Separate streams and detect index aliasing.
5. Why restrict page crossings? Avoid speculative translation and permission assumptions.
6. What is a late prefetch? Demand arrives before its fill.
7. How measure pollution? Compare with a demand-only shadow cache; timing differences complicate attribution.
8. Why insert prefetches at LRU? Protect demand lines until usefulness is demonstrated.
9. Why not report IPC here? Trace lacks instruction retirement and execution dependencies.
10. How validate? Directed patterns, randomized invariants, cross-language comparisons, then calibrated trace experiments.
