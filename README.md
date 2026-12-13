<p align="center">
  <img src="./assets/banner.svg" alt="Awesome Streaming TFMs" width="100%">
</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://img.shields.io/badge/awesome-streaming%20TFMs-0F766E?style=flat-square&labelColor=111827" alt="Awesome Streaming TFMs"></a>
  <a href="#papers"><img src="https://img.shields.io/badge/papers-18-0F766E?style=flat-square&labelColor=111827" alt="Papers"></a>
  <a href="#weekly-updates"><img src="https://img.shields.io/badge/updated-2026--12--13-0F766E?style=flat-square&labelColor=111827" alt="Last Updated"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-CC0--1.0-0F766E?style=flat-square&labelColor=111827" alt="License: CC0-1.0"></a>
</p>

A weekly-updated bibliography of research on **Tabular Foundation Models (TFMs)** and **tabular in-context learning** under streaming data, concept drift, temporal distribution shift, and bounded context budgets.

## Contents

- [Streaming Adaptation & Bounded Context](#streaming-adaptation--bounded-context) (7)
- [Concept Drift, Recurring Drift & Continual Learning](#concept-drift-recurring-drift--continual-learning) (6)
- [Distillation & Deployment Under Drift](#distillation--deployment-under-drift) (1)
- [Benchmarks, Generators & Theory](#benchmarks-generators--theory) (4)
- [Scope and Inclusion Criteria](#scope-and-inclusion-criteria)
- [Data Files and Citation](#data-files-and-citation)
- [Weekly Updates](#weekly-updates)
- [Contributing](#contributing)

## Papers

### Streaming Adaptation & Bounded Context

| Year | Paper | Authors | Links | Focus |
| :---: | :--- | :--- | :--- | :--- |
| 2026 | **Bounded Context Management for Tabular Foundation Models on Stream Learning** | Lee, Jinmo et al. | [arXiv](https://arxiv.org/abs/2606.18677) · [PDF](https://arxiv.org/pdf/2606.18677) | Manages fixed-size context windows for TFMs operating on nonstationary data streams. |
| 2026 | **CRUMB: Efficient Prior Fitted Network Inference via Distributionally Matched Context Batching** | Jamie Heredge et al. | [arXiv](https://arxiv.org/abs/2606.11473) · [PDF](https://arxiv.org/pdf/2606.11473) | Selects distributionally matched context batches to align support sets with shifting streams. |
| 2026 | **In-context Learning of Evolving Data Streams with Tabular Foundational Models**(*ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD)*) | Afonso Lourenço et al. | [arXiv](https://arxiv.org/abs/2502.16840) · [PDF](https://arxiv.org/pdf/2502.16840) | Uses a dual-buffer FIFO context policy for in-context learning on evolving data streams. |
| 2026 | **Manifold-Aligned In-Context Learning: Hybrid Retrieval-Augmented Tabular Foundation Models for Ambient Intelligence**(*IEEE Internet of Things Journal*) | Baobing Zhang et al. | [DOI](https://doi.org/10.1109/jiot.2026.3720795) · [PDF](https://patrick.holthaus.info/publications/Zhang2026b.pdf) | Combines a recent temporal anchor with NCA manifold retrieval under a fixed context budget on ambient-sensor streams. |
| 2026 | **Rethinking Tabular Foundation Models On Data Streams** | Nilesh Verma et al. | [arXiv](https://arxiv.org/abs/2610.05352) · [PDF](https://arxiv.org/pdf/2610.05352) | Evaluates TFMs under prequential streaming protocols and identifies latency and adaptation bottlenecks. |
| 2026 | **Sparse Adaptation for In-Context Learning on Data Streams** | J. Neves et al. | [arXiv](https://arxiv.org/abs/2611.33325) · [PDF](https://arxiv.org/pdf/2611.33325) | Reuses KV-caches between drift events and triggers class-proportional refits via prequential error and online micro-clustering. |
| 2026 | **Streaming Hierarchical Inference with Tabular Foundation Models** | Vítor Crista et al. | [arXiv](https://arxiv.org/abs/2609.07956) · [PDF](https://arxiv.org/pdf/2609.07956) | Introduces hierarchical streaming inference to scale TFMs across continuous streams. |

### Concept Drift, Recurring Drift & Continual Learning

| Year | Paper | Authors | Links | Focus |
| :---: | :--- | :--- | :--- | :--- |
| 2026 | **Bridging Streaming Continual Learning via In-Context Large Tabular Models**(*CEUR Workshop Proceedings*) | Afonso Lourenço et al. | [arXiv](https://arxiv.org/abs/2512.11668) · [PDF](https://arxiv.org/pdf/2512.11668) | Applies in-context learning with large tabular models to streaming continual learning without gradient updates. |
| 2026 | **NOMADD: Numerical Optimization of Models Adapting to Data Drift** | Swapn Shah, Keith Burghardt | [arXiv](https://arxiv.org/abs/2608.02845) · [PDF](https://arxiv.org/pdf/2608.02845) | Formulates numerical optimization procedures for adapting tabular models under data drift. |
| 2026 | **Recall or Relearn? A Mixture of In-Context Experts for Recurring Concept Drift** | Zhangkai Wu et al. | [arXiv](https://arxiv.org/abs/2610.36585) · [PDF](https://arxiv.org/pdf/2610.36585) | Uses a mixture of in-context experts to detect recurring concept drift and reuse prior context memories. |
| 2025 | **Feature-aware Modulation for Learning from Temporal Tabular Data**(*neural information processing systems*) | Hao-Run Cai, Han-Jia Ye | [arXiv](https://arxiv.org/abs/2512.03678) · [PDF](https://arxiv.org/pdf/2512.03678) | Modulates tabular representations at the feature level to track temporal shifts across sequential tables. |
| 2025 | **In-Context Adaptation to Concept Drift for Learned Database Operations**(*International Conference on Machine Learning*) | Jiaqi Zhu et al. | [arXiv](https://arxiv.org/abs/2505.04404) · [PDF](https://arxiv.org/pdf/2505.04404) | Applies in-context adaptation to handle concept drift in learned database components over changing workloads. |
| 2024 | **Drift-Resilient TabPFN: In-Context Learning Temporal Distribution Shifts on Tabular Data**(*neural information processing systems*) | Kai Helli et al. | [arXiv](https://arxiv.org/abs/2411.10634) · [PDF](https://arxiv.org/pdf/2411.10634) | Pretrains TabPFN on synthetic temporal shifts for zero-shot in-context adaptation without parameter updates. |

### Distillation & Deployment Under Drift

| Year | Paper | Authors | Links | Focus |
| :---: | :--- | :--- | :--- | :--- |
| 2026 | **Coverage Beats Chronology: Distilling Tabular Foundation Models for Drifting, Rare-Event Financial Risk**(*ACM International Conference on AI in Finance (ICAIF)*) | Tian Qin | [DOI](https://doi.org/10.1145/3858063.3858811) | Distills TabICLv2 into CPU trees on five drifting fraud streams (96% gain retention, 107x batched speedup); target coverage beats forward-chained chronology 6:1 on BAF. |

### Benchmarks, Generators & Theory

| Year | Paper | Authors | Links | Focus |
| :---: | :--- | :--- | :--- | :--- |
| 2026 | **CaDrift: A Time-dependent Causal Generator of Drifting Data Streams** | Eduardo Victor Lima Barboza et al. | [arXiv](https://arxiv.org/abs/2602.20329) · [PDF](https://arxiv.org/pdf/2602.20329) | Generates synthetic drifting data streams from time-dependent structural causal models for benchmarking. |
| 2026 | **Evaluating temporal robustness of tabular foundation models under real-world population drift in longitudinal health surveillance**(*Informatics in Medicine Unlocked*) | Guilherme Dal Bianco et al. | [DOI](https://doi.org/10.1016/j.imu.2026.101841) | Benchmarks TabPFN, DR-TabPFN, XGBoost, and Adaptive Hoeffding Tree on 744,000 VIGITEL interviews (2006 to 2023) under population drift and feature dropout. |
| 2026 | **The Anatomy and Boundary of Adaptation under Temporal Tabular Shift** | Tianyu Wang et al. | [arXiv](https://arxiv.org/abs/2609.12136) · [PDF](https://arxiv.org/pdf/2609.12136) | Derives identifiability and projection walls for prequential adaptation of frozen TFMs and tests proxies on eight industrial streams. |
| 2025 | **Understanding the Limits of Deep Tabular Methods with Temporal Shift**(*International Conference on Machine Learning*) | Hao-Run Cai, Han-Jia Ye | [arXiv](https://arxiv.org/abs/2502.20260) · [PDF](https://arxiv.org/pdf/2502.20260) | Evaluates deep tabular models and TFMs under temporal shift and documents degradation relative to tree baselines. |

## Scope and Inclusion Criteria

Every entry directly studies TFMs or tabular in-context learning in at least one of four settings:
- Streaming or prequential learning with bounded context management
- Concept drift, recurring drift, or temporal distribution shift
- Distillation and low-latency deployment of TFMs on drifting streams
- Drifting stream generators, longitudinal benchmarks, or theoretical limits of TFM adaptation

Static-table TFM backbones, vision/audio/video streaming, pure LLM papers, and static domain applications are excluded.

## Data Files and Citation

- [`papers.json`](./papers.json): Machine-readable metadata for all entries (title, authors, year, venue, arXiv ID, DOI, category, and summary).
- [`papers.bib`](./papers.bib): BibTeX entries ready for LaTeX, Zotero, or JabRef.

## Weekly Updates

New entries are discovered each Monday through forward-citation tracking on OpenAlex and the Semantic Scholar Graph API from 13 core seeds plus promoted papers (up to snowball depth 3). Candidates pass dual-axis keyword filtering and a manual scope check before entering the tables.

## Contributing

To suggest a missing paper or correction, open an issue or pull request following [`CONTRIBUTING.md`](./CONTRIBUTING.md).

## License

This repository is dedicated to the public domain under [CC0 1.0 Universal](./LICENSE).
