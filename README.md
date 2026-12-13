# Awesome Streaming TFMs

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![Papers](https://img.shields.io/badge/papers-18-blue.svg)](#papers) [![Last Updated](https://img.shields.io/badge/updated-2026-12-13-brightgreen.svg)](#)

A curated, weekly-updated collection of research papers on **Tabular Foundation Models (TFMs)** and **tabular in-context learning** for **streaming data, concept drift, recurring drift, temporal distribution shift, and bounded context management**.

## Scope & Inclusion Criteria

This list is intentionally strict. Every paper included directly targets TFMs or tabular in-context learning under at least one of:
- Streaming / prequential learning and bounded context management
- Concept drift, recurring drift, or temporal distribution shift
- Distillation or low-latency deployment of TFMs on drifting streams
- Drifting stream generators, longitudinal benchmarks, or theoretical adaptation limits for TFMs

Generic static-table TFM backbones, vision/audio/video streaming, pure LLM papers, and static domain applications are excluded.

## Quick Use

- Browse papers by theme below.
- Use [`papers.json`](./papers.json) for machine-readable metadata (titles, authors, DOIs, arXiv IDs, categories, summaries).
- Import [`papers.bib`](./papers.bib) directly into LaTeX, Zotero, or JabRef.

## Papers

### Streaming Adaptation & Bounded Context

- **Bounded Context Management for Tabular Foundation Models on Stream Learning** — Lee, Jinmo et al. (2026) — [arXiv:2606.18677](https://arxiv.org/abs/2606.18677) | [PDF](https://arxiv.org/pdf/2606.18677)
  - Bounded context management for tabular foundation models on evolving data streams.
- **CRUMB: Efficient Prior Fitted Network Inference via Distributionally Matched Context Batching** — Jamie Heredge et al. (2026) — [arXiv:2606.11473](https://arxiv.org/abs/2606.11473) | [PDF](https://arxiv.org/pdf/2606.11473)
  - Distributionally matched context batching to maintain representative in-context sets under streaming shifts.
- **In-context Learning of Evolving Data Streams with Tabular Foundational Models** — Afonso Lourenço et al. (2026) · *ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD)* — [arXiv:2502.16840](https://arxiv.org/abs/2502.16840) | [PDF](https://arxiv.org/pdf/2502.16840)
  - Dual-buffer FIFO context management enabling in-context learning of evolving data streams with tabular foundation models.
- **Manifold-Aligned In-Context Learning: Hybrid Retrieval-Augmented Tabular Foundation Models for Ambient Intelligence** — Baobing Zhang et al. (2026) · *IEEE Internet of Things Journal* — [DOI:10.1109/jiot.2026.3720795](https://doi.org/10.1109/jiot.2026.3720795) | [PDF](https://patrick.holthaus.info/publications/Zhang2026b.pdf)
  - Hybrid temporal-anchor and NCA manifold-retrieval TFM inference under fixed context budgets for nonstationary ambient-sensor streams.
- **Rethinking Tabular Foundation Models On Data Streams** — Nilesh Verma et al. (2026) — [arXiv:2610.05352](https://arxiv.org/abs/2610.05352) | [PDF](https://arxiv.org/pdf/2610.05352)
  - Critically evaluates tabular foundation models in prequential streaming settings and examines practical bottlenecks for online deployment.
- **Sparse Adaptation for In-Context Learning on Data Streams** — J. Neves et al. (2026) — [arXiv:2611.33325](https://arxiv.org/abs/2611.33325) | [PDF](https://arxiv.org/pdf/2611.33325)
  - Sparse TFM adaptation reusing KV-caches between drift events, guided by prequential error monitoring and online class-specific micro-clustering.
- **Streaming Hierarchical Inference with Tabular Foundation Models** — Vítor Crista et al. (2026) — [arXiv:2609.07956](https://arxiv.org/abs/2609.07956) | [PDF](https://arxiv.org/pdf/2609.07956)
  - Streaming hierarchical inference architecture for scaling tabular foundation models on continuous streams.

### Concept Drift, Recurring Drift & Continual Learning

- **Bridging Streaming Continual Learning via In-Context Large Tabular Models** — Afonso Lourenço et al. (2026) · *CEUR Workshop Proceedings* — [arXiv:2512.11668](https://arxiv.org/abs/2512.11668) | [PDF](https://arxiv.org/pdf/2512.11668)
  - Bridges streaming continual learning via in-context learning with large tabular models without gradient-based parameter updates.
- **NOMADD: Numerical Optimization of Models Adapting to Data Drift** — Swapn Shah, Keith Burghardt (2026) — [arXiv:2608.02845](https://arxiv.org/abs/2608.02845) | [PDF](https://arxiv.org/pdf/2608.02845)
  - Numerical optimization framework for adapting tabular models to evolving data drift.
- **Recall or Relearn? A Mixture of In-Context Experts for Recurring Concept Drift** — Zhangkai Wu et al. (2026) — [arXiv:2610.36585](https://arxiv.org/abs/2610.36585) | [PDF](https://arxiv.org/pdf/2610.36585)
  - Mixture of in-context experts designed specifically to detect and reuse contexts across recurring concept drift.
- **Feature-aware Modulation for Learning from Temporal Tabular Data** — Hao-Run Cai, Han-Jia Ye (2025) · *neural information processing systems* — [arXiv:2512.03678](https://arxiv.org/abs/2512.03678) | [PDF](https://arxiv.org/pdf/2512.03678)
  - Feature-aware modulation mechanisms for adapting tabular models to temporal tabular data.
- **In-Context Adaptation to Concept Drift for Learned Database Operations** — Jiaqi Zhu et al. (2025) · *International Conference on Machine Learning* — [arXiv:2505.04404](https://arxiv.org/abs/2505.04404) | [PDF](https://arxiv.org/pdf/2505.04404)
  - In-context adaptation to concept drift for learned database workloads and dynamic tabular systems.
- **Drift-Resilient TabPFN: In-Context Learning Temporal Distribution Shifts on Tabular Data** — Kai Helli et al. (2024) · *neural information processing systems* — [arXiv:2411.10634](https://arxiv.org/abs/2411.10634) | [PDF](https://arxiv.org/pdf/2411.10634)
  - Pretrains TabPFN on synthetic temporal distribution shifts to enable zero-shot in-context adaptation to drifting tabular data.

### Distillation & Deployment Under Drift

- **Coverage Beats Chronology: Distilling Tabular Foundation Models for Drifting, Rare-Event Financial Risk** — Tian Qin (2026) · *ACM International Conference on AI in Finance (ICAIF)* — [DOI:10.1145/3858063.3858811](https://doi.org/10.1145/3858063.3858811)
  - Distills TabICLv2 into CPU-ready trees across five drifting fraud streams (retaining 96% incremental gain at 107x speedup) and shows target coverage beats forward-chained chronology 6:1.

### Benchmarks, Generators & Theory

- **CaDrift: A Time-dependent Causal Generator of Drifting Data Streams** — Eduardo Victor Lima Barboza et al. (2026) — [arXiv:2602.20329](https://arxiv.org/abs/2602.20329) | [PDF](https://arxiv.org/pdf/2602.20329)
  - Time-dependent causal generator for synthesizing realistic drifting data streams to benchmark streaming tabular models.
- **Evaluating temporal robustness of tabular foundation models under real-world population drift in longitudinal health surveillance** — Guilherme Dal Bianco et al. (2026) · *Informatics in Medicine Unlocked* — [DOI:10.1016/j.imu.2026.101841](https://doi.org/10.1016/j.imu.2026.101841)
  - 18-year longitudinal benchmark (744K VIGITEL interviews) comparing TabPFN, DR-TabPFN, XGBoost, and Adaptive Hoeffding Tree under real-world population drift.
- **The Anatomy and Boundary of Adaptation under Temporal Tabular Shift** — Tianyu Wang et al. (2026) — [arXiv:2609.12136](https://arxiv.org/abs/2609.12136) | [PDF](https://arxiv.org/pdf/2609.12136)
  - Diagnostic anatomy and theoretical identifiability/projection walls for prequential adaptation of frozen TFMs under temporal tabular shift.
- **Understanding the Limits of Deep Tabular Methods with Temporal Shift** — Hao-Run Cai, Han-Jia Ye (2025) · *International Conference on Machine Learning* — [arXiv:2502.20260](https://arxiv.org/abs/2502.20260) | [PDF](https://arxiv.org/pdf/2502.20260)
  - Systematic evaluation exposing the limitations of deep tabular models and TFMs under real-world temporal distribution shift.

## Weekly Automated Updates

This repository is updated weekly via a forward-citation snowballing pipeline querying OpenAlex and the Semantic Scholar Graph API from core streaming-TFM seeds, followed by dual-axis filtering and a strict research gate.

## Contributing

Missing a relevant paper? Open an issue or pull request following [`CONTRIBUTING.md`](./CONTRIBUTING.md).

## License

To the extent possible under law, this repository is dedicated to the public domain under [CC0 1.0 Universal](./LICENSE).
