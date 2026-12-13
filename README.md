<p align="center">
  <img src="./assets/banner.svg" alt="Awesome Streaming TFMs" width="100%">
</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://img.shields.io/badge/awesome-streaming%20TFMs-0F766E?style=flat-square&labelColor=111827" alt="Awesome Streaming TFMs"></a>
  <a href="#papers"><img src="https://img.shields.io/badge/papers-18-0F766E?style=flat-square&labelColor=111827" alt="Papers"></a>
  <a href="#open-source-repositories"><img src="https://img.shields.io/badge/repos-18-0F766E?style=flat-square&labelColor=111827" alt="Open-Source Repositories"></a>
  <a href="#weekly-updates"><img src="https://img.shields.io/badge/updated-2026--12--13-0F766E?style=flat-square&labelColor=111827" alt="Last Updated"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-CC0--1.0-0F766E?style=flat-square&labelColor=111827" alt="License: CC0-1.0"></a>
</p>

A weekly-updated bibliography of research on **Tabular Foundation Models (TFMs)** and **tabular in-context learning** under streaming data, concept drift, temporal distribution shift, and bounded context budgets. Papers within each section are ordered by OpenAlex citation count, and open-source repositories are ordered by GitHub stars.

> [!NOTE]
> Frozen tabular foundation models adapt through in-context examples rather than gradient updates, which creates distinct failure modes on continuous streams: fixed context budgets, per-step prequential latency, and silent degradation under concept drift. Each paper row below labels its publication venue or `Preprint` status so readers can inspect evidence maturity directly.

## Contents

- [Papers](#papers)
  - [Streaming Adaptation & Bounded Context](#streaming-adaptation--bounded-context) (7)
  - [Concept Drift, Recurring Drift & Continual Learning](#concept-drift-recurring-drift--continual-learning) (6)
  - [Distillation & Deployment Under Drift](#distillation--deployment-under-drift) (1)
  - [Benchmarks, Generators & Theory](#benchmarks-generators--theory) (4)
- [Open-Source Repositories](#open-source-repositories) (18)
  - [Paper Implementations](#paper-implementations)
  - [Tabular Foundation Models & Benchmarks](#tabular-foundation-models--benchmarks)
  - [Streaming ML & Concept Drift Frameworks](#streaming-ml--concept-drift-frameworks)
- [Datasets & Stream Benchmarks](#datasets--stream-benchmarks) (5)
- [Scope and Inclusion Criteria](#scope-and-inclusion-criteria)
- [Data Files](#data-files)
- [Weekly Updates](#weekly-updates)
- [Contributing](#contributing)

## Papers

### Streaming Adaptation & Bounded Context

| Paper | Authors | Focus | Links | Year | Cites |
| :--- | :--- | :--- | :--- | :---: | :---: |
| **In-context Learning of Evolving Data Streams with Tabular Foundational Models** (*ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD)*) | Afonso Lourenço et al. | Uses a dual-buffer FIFO context policy for in-context learning on evolving data streams. | [arXiv](https://arxiv.org/abs/2502.16840) · [PDF](https://arxiv.org/pdf/2502.16840) | ![2026](https://img.shields.io/badge/2026-111827?style=flat-square) | ![cites 19](https://img.shields.io/badge/cites-19-0F766E?style=flat-square&labelColor=111827) |
| **Bounded Context Management for Tabular Foundation Models on Stream Learning** (*Preprint*) | Lee, Jinmo et al. | Manages fixed-size context windows for TFMs operating on nonstationary data streams. | [arXiv](https://arxiv.org/abs/2606.18677) · [PDF](https://arxiv.org/pdf/2606.18677) · [Code](https://github.com/morcellinus/CURE-ICML-FMSD) | ![2026](https://img.shields.io/badge/2026-111827?style=flat-square) | ![cites 3](https://img.shields.io/badge/cites-3-0F766E?style=flat-square&labelColor=111827) |
| **CRUMB: Efficient Prior Fitted Network Inference via Distributionally Matched Context Batching** (*Preprint*) | Jamie Heredge et al. | Selects distributionally matched context batches to align support sets with shifting streams. | [arXiv](https://arxiv.org/abs/2606.11473) · [PDF](https://arxiv.org/pdf/2606.11473) | ![2026](https://img.shields.io/badge/2026-111827?style=flat-square) | ![cites 3](https://img.shields.io/badge/cites-3-0F766E?style=flat-square&labelColor=111827) |
| **Streaming Hierarchical Inference with Tabular Foundation Models** (*Preprint*) | Vítor Crista et al. | Introduces hierarchical streaming inference to scale TFMs across continuous streams. | [arXiv](https://arxiv.org/abs/2609.07956) · [PDF](https://arxiv.org/pdf/2609.07956) | ![2026](https://img.shields.io/badge/2026-111827?style=flat-square) | ![cites 1](https://img.shields.io/badge/cites-1-0F766E?style=flat-square&labelColor=111827) |
| **Manifold-Aligned In-Context Learning: Hybrid Retrieval-Augmented Tabular Foundation Models for Ambient Intelligence** (*IEEE Internet of Things Journal*) | Baobing Zhang et al. | Combines a recent temporal anchor with NCA manifold retrieval under a fixed context budget on ambient-sensor streams. | [DOI](https://doi.org/10.1109/jiot.2026.3720795) · [PDF](https://patrick.holthaus.info/publications/Zhang2026b.pdf) | ![2026](https://img.shields.io/badge/2026-111827?style=flat-square) | ![cites 0](https://img.shields.io/badge/cites-0-374151?style=flat-square&labelColor=111827) |
| **Rethinking Tabular Foundation Models On Data Streams** (*Preprint*) | Nilesh Verma et al. | Evaluates TFMs under prequential streaming protocols and identifies latency and adaptation bottlenecks. | [arXiv](https://arxiv.org/abs/2610.05352) · [PDF](https://arxiv.org/pdf/2610.05352) | ![2026](https://img.shields.io/badge/2026-111827?style=flat-square) | ![cites 0](https://img.shields.io/badge/cites-0-374151?style=flat-square&labelColor=111827) |
| **Sparse Adaptation for In-Context Learning on Data Streams** (*Preprint*) | J. Neves et al. | Reuses KV-caches between drift events and triggers class-proportional refits via prequential error and online micro-clustering. | [arXiv](https://arxiv.org/abs/2611.33325) · [PDF](https://arxiv.org/pdf/2611.33325) | ![2026](https://img.shields.io/badge/2026-111827?style=flat-square) | ![cites 0](https://img.shields.io/badge/cites-0-374151?style=flat-square&labelColor=111827) |

### Concept Drift, Recurring Drift & Continual Learning

| Paper | Authors | Focus | Links | Year | Cites |
| :--- | :--- | :--- | :--- | :---: | :---: |
| **Drift-Resilient TabPFN: In-Context Learning Temporal Distribution Shifts on Tabular Data** (*NeurIPS*) | Kai Helli et al. | Pretrains TabPFN on synthetic temporal shifts for zero-shot in-context adaptation without parameter updates. | [arXiv](https://arxiv.org/abs/2411.10634) · [PDF](https://arxiv.org/pdf/2411.10634) · [Code](https://github.com/automl/Drift-Resilient_TabPFN) | ![2024](https://img.shields.io/badge/2024-111827?style=flat-square) | ![cites 77](https://img.shields.io/badge/cites-77-0F766E?style=flat-square&labelColor=111827) |
| **Bridging Streaming Continual Learning via In-Context Large Tabular Models** (*CEUR Workshop Proceedings*) | Afonso Lourenço et al. | Applies in-context learning with large tabular models to streaming continual learning without gradient updates. | [arXiv](https://arxiv.org/abs/2512.11668) · [PDF](https://arxiv.org/pdf/2512.11668) | ![2026](https://img.shields.io/badge/2026-111827?style=flat-square) | ![cites 9](https://img.shields.io/badge/cites-9-0F766E?style=flat-square&labelColor=111827) |
| **In-Context Adaptation to Concept Drift for Learned Database Operations** (*International Conference on Machine Learning*) | Jiaqi Zhu et al. | Applies in-context adaptation to handle concept drift in learned database components over changing workloads. | [arXiv](https://arxiv.org/abs/2505.04404) · [PDF](https://arxiv.org/pdf/2505.04404) · [Code](https://github.com/zjiaqi725/FLAIR) | ![2025](https://img.shields.io/badge/2025-111827?style=flat-square) | ![cites 8](https://img.shields.io/badge/cites-8-0F766E?style=flat-square&labelColor=111827) |
| **Feature-aware Modulation for Learning from Temporal Tabular Data** (*NeurIPS*) | Hao-Run Cai, Han-Jia Ye | Modulates tabular representations at the feature level to track temporal shifts across sequential tables. | [arXiv](https://arxiv.org/abs/2512.03678) · [PDF](https://arxiv.org/pdf/2512.03678) · [Code](https://github.com/LAMDA-Tabular/Tabular-Temporal-Modulation) | ![2025](https://img.shields.io/badge/2025-111827?style=flat-square) | ![cites 7](https://img.shields.io/badge/cites-7-0F766E?style=flat-square&labelColor=111827) |
| **Recall or Relearn? A Mixture of In-Context Experts for Recurring Concept Drift** (*Preprint*) | Zhangkai Wu et al. | Uses a mixture of in-context experts to detect recurring concept drift and reuse prior context memories. | [arXiv](https://arxiv.org/abs/2610.36585) · [PDF](https://arxiv.org/pdf/2610.36585) | ![2026](https://img.shields.io/badge/2026-111827?style=flat-square) | ![cites 1](https://img.shields.io/badge/cites-1-0F766E?style=flat-square&labelColor=111827) |
| **NOMADD: Numerical Optimization of Models Adapting to Data Drift** (*Preprint*) | Swapn Shah, Keith Burghardt | Formulates numerical optimization procedures for adapting tabular models under data drift. | [arXiv](https://arxiv.org/abs/2608.02845) · [PDF](https://arxiv.org/pdf/2608.02845) | ![2026](https://img.shields.io/badge/2026-111827?style=flat-square) | ![cites 0](https://img.shields.io/badge/cites-0-374151?style=flat-square&labelColor=111827) |

### Distillation & Deployment Under Drift

| Paper | Authors | Focus | Links | Year | Cites |
| :--- | :--- | :--- | :--- | :---: | :---: |
| **Coverage Beats Chronology: Distilling Tabular Foundation Models for Drifting, Rare-Event Financial Risk** (*ACM International Conference on AI in Finance (ICAIF)*) | Tian Qin | Distills TabICLv2 into CPU trees on five drifting fraud streams (96% gain retention, 107x batched speedup); target coverage beats forward-chained chronology 6:1 on BAF. | [DOI](https://doi.org/10.1145/3858063.3858811) | ![2026](https://img.shields.io/badge/2026-111827?style=flat-square) | ![cites 0](https://img.shields.io/badge/cites-0-374151?style=flat-square&labelColor=111827) |

### Benchmarks, Generators & Theory

| Paper | Authors | Focus | Links | Year | Cites |
| :--- | :--- | :--- | :--- | :---: | :---: |
| **Understanding the Limits of Deep Tabular Methods with Temporal Shift** (*International Conference on Machine Learning*) | Hao-Run Cai, Han-Jia Ye | Evaluates deep tabular models and TFMs under temporal shift and documents degradation relative to tree baselines. | [arXiv](https://arxiv.org/abs/2502.20260) · [PDF](https://arxiv.org/pdf/2502.20260) · [Code](https://github.com/LAMDA-Tabular/Tabular-Temporal-Shift) | ![2025](https://img.shields.io/badge/2025-111827?style=flat-square) | ![cites 18](https://img.shields.io/badge/cites-18-0F766E?style=flat-square&labelColor=111827) |
| **CaDrift: A Time-dependent Causal Generator of Drifting Data Streams** (*Preprint*) | Eduardo Victor Lima Barboza et al. | Generates synthetic drifting data streams from time-dependent structural causal models for benchmarking. | [arXiv](https://arxiv.org/abs/2602.20329) · [PDF](https://arxiv.org/pdf/2602.20329) · [Code](https://github.com/eduardovlb/CaDrift) | ![2026](https://img.shields.io/badge/2026-111827?style=flat-square) | ![cites 1](https://img.shields.io/badge/cites-1-0F766E?style=flat-square&labelColor=111827) |
| **Evaluating temporal robustness of tabular foundation models under real-world population drift in longitudinal health surveillance** (*Informatics in Medicine Unlocked*) | Guilherme Dal Bianco et al. | Benchmarks TabPFN, DR-TabPFN, XGBoost, and Adaptive Hoeffding Tree on 744,000 VIGITEL interviews (2006 to 2023) under population drift and feature dropout. | [DOI](https://doi.org/10.1016/j.imu.2026.101841) | ![2026](https://img.shields.io/badge/2026-111827?style=flat-square) | ![cites 0](https://img.shields.io/badge/cites-0-374151?style=flat-square&labelColor=111827) |
| **The Anatomy and Boundary of Adaptation under Temporal Tabular Shift** (*Preprint*) | Tianyu Wang et al. | Derives identifiability and projection walls for prequential adaptation of frozen TFMs and tests proxies on eight industrial streams. | [arXiv](https://arxiv.org/abs/2609.12136) · [PDF](https://arxiv.org/pdf/2609.12136) | ![2026](https://img.shields.io/badge/2026-111827?style=flat-square) | ![cites 0](https://img.shields.io/badge/cites-0-374151?style=flat-square&labelColor=111827) |

## Open-Source Repositories

Open-source implementations from the included papers alongside core tabular foundation models and streaming frameworks referenced across the literature. Ordered by GitHub stars within each subsection.

### Paper Implementations

| Repository | Paper | Focus | Stars |
| :--- | :--- | :--- | :---: |
| [**automl/Drift-Resilient_TabPFN**](https://github.com/automl/Drift-Resilient_TabPFN) | [Drift-Resilient TabPFN](https://arxiv.org/abs/2411.10634) | Pretrains TabPFN on synthetic temporal shifts for zero-shot in-context adaptation without parameter updates. | [![★ 32](https://img.shields.io/badge/%E2%98%85-32-0F766E?style=flat-square&labelColor=111827)](https://github.com/automl/Drift-Resilient_TabPFN/stargazers) |
| [**LAMDA-Tabular/Tabular-Temporal-Modulation**](https://github.com/LAMDA-Tabular/Tabular-Temporal-Modulation) | [Feature-aware Modulation](https://arxiv.org/abs/2512.03678) | Modulates tabular representations at the feature level to track temporal shifts across sequential tables. | [![★ 16](https://img.shields.io/badge/%E2%98%85-16-0F766E?style=flat-square&labelColor=111827)](https://github.com/LAMDA-Tabular/Tabular-Temporal-Modulation/stargazers) |
| [**LAMDA-Tabular/Tabular-Temporal-Shift**](https://github.com/LAMDA-Tabular/Tabular-Temporal-Shift) | [Limits of Deep Tabular Methods with Temporal Shift](https://arxiv.org/abs/2502.20260) | Evaluates deep tabular models and TFMs under temporal shift and documents degradation relative to tree baselines. | [![★ 15](https://img.shields.io/badge/%E2%98%85-15-0F766E?style=flat-square&labelColor=111827)](https://github.com/LAMDA-Tabular/Tabular-Temporal-Shift/stargazers) |
| [**morcellinus/CURE-ICML-FMSD**](https://github.com/morcellinus/CURE-ICML-FMSD) | [CURE](https://arxiv.org/abs/2606.18677) | Manages fixed-size context windows for TFMs operating on nonstationary data streams. | [![★ 7](https://img.shields.io/badge/%E2%98%85-7-0F766E?style=flat-square&labelColor=111827)](https://github.com/morcellinus/CURE-ICML-FMSD/stargazers) |
| [**zjiaqi725/FLAIR**](https://github.com/zjiaqi725/FLAIR) | [FLAIR](https://arxiv.org/abs/2505.04404) | Applies in-context adaptation to handle concept drift in learned database components over changing workloads. | [![★ 6](https://img.shields.io/badge/%E2%98%85-6-0F766E?style=flat-square&labelColor=111827)](https://github.com/zjiaqi725/FLAIR/stargazers) |
| [**eduardovlb/CaDrift**](https://github.com/eduardovlb/CaDrift) | [CaDrift](https://arxiv.org/abs/2602.20329) | Generates synthetic drifting data streams from time-dependent structural causal models for benchmarking. | [![★ 3](https://img.shields.io/badge/%E2%98%85-3-0F766E?style=flat-square&labelColor=111827)](https://github.com/eduardovlb/CaDrift/stargazers) |

### Tabular Foundation Models & Benchmarks

| Repository | Description | Stars |
| :--- | :--- | :---: |
| [**PriorLabs/TabPFN**](https://github.com/PriorLabs/TabPFN) | Prior-data fitted network for zero-shot tabular classification and regression, used as the primary backbone across streaming TFM studies. | [![★ 8.6k](https://img.shields.io/badge/%E2%98%85-8.6k-0F766E?style=flat-square&labelColor=111827)](https://github.com/PriorLabs/TabPFN/stargazers) |
| [**soda-inria/tabicl**](https://github.com/soda-inria/tabicl) | Open tabular foundation model (TabICL / TabICLv2) for scalable in-context learning on large tables and distilled streaming pipelines. | [![★ 1.5k](https://img.shields.io/badge/%E2%98%85-1.5k-0F766E?style=flat-square&labelColor=111827)](https://github.com/soda-inria/tabicl/stargazers) |
| [**LAMDA-Tabular/TALENT**](https://github.com/LAMDA-Tabular/TALENT) | Tabular deep learning toolkit and benchmark covering 35+ deep models, TFMs, and temporal-shift evaluation utilities. | [![★ 873](https://img.shields.io/badge/%E2%98%85-873-0F766E?style=flat-square&labelColor=111827)](https://github.com/LAMDA-Tabular/TALENT/stargazers) |
| [**PriorLabs/tabpfn-time-series**](https://github.com/PriorLabs/tabpfn-time-series) | Zero-shot time-series forecasting built on TabPFN via tabular feature representations. | [![★ 484](https://img.shields.io/badge/%E2%98%85-484-0F766E?style=flat-square&labelColor=111827)](https://github.com/PriorLabs/tabpfn-time-series/stargazers) |
| [**autogluon/tabarena**](https://github.com/autogluon/tabarena) | Living benchmark for tabular machine learning comparing TFMs, gradient-boosted trees, and neural baselines. | [![★ 385](https://img.shields.io/badge/%E2%98%85-385-0F766E?style=flat-square&labelColor=111827)](https://github.com/autogluon/tabarena/stargazers) |
| [**PriorLabs/tabpfn-extensions**](https://github.com/PriorLabs/tabpfn-extensions) | Community extensions for TabPFN including post-hoc ensembling, interpretability, and adaptation utilities. | [![★ 349](https://img.shields.io/badge/%E2%98%85-349-0F766E?style=flat-square&labelColor=111827)](https://github.com/PriorLabs/tabpfn-extensions/stargazers) |
| [**layer6ai-labs/TabDPT-inference**](https://github.com/layer6ai-labs/TabDPT-inference) | Inference code for TabDPT, a tabular foundation model pretrained with retrieval-based in-context learning on real data. | [![★ 132](https://img.shields.io/badge/%E2%98%85-132-0F766E?style=flat-square&labelColor=111827)](https://github.com/layer6ai-labs/TabDPT-inference/stargazers) |
| [**yandex-research/tabred**](https://github.com/yandex-research/tabred) | Industry-grade tabular benchmark (ICLR 2025) featuring time-based splits to evaluate temporal distribution shift. | [![★ 100](https://img.shields.io/badge/%E2%98%85-100-0F766E?style=flat-square&labelColor=111827)](https://github.com/yandex-research/tabred/stargazers) |

### Streaming ML & Concept Drift Frameworks

| Repository | Description | Stars |
| :--- | :--- | :---: |
| [**online-ml/river**](https://github.com/online-ml/river) | Python library for online machine learning, concept drift detectors (ADWIN, KSWIN, Page-Hinkley), and prequential evaluation. | [![★ 6.1k](https://img.shields.io/badge/%E2%98%85-6.1k-0F766E?style=flat-square&labelColor=111827)](https://github.com/online-ml/river/stargazers) |
| [**Waikato/moa**](https://github.com/Waikato/moa) | Massive Online Analysis framework in Java for evolving data stream mining, drift generators, and prequential benchmarks. | [![★ 671](https://img.shields.io/badge/%E2%98%85-671-0F766E?style=flat-square&labelColor=111827)](https://github.com/Waikato/moa/stargazers) |
| [**selimfirat/pysad**](https://github.com/selimfirat/pysad) | Python framework for streaming anomaly detection with 50+ online univariate and multivariate detectors, drift handling, probability calibration, and prequential evaluation. | [![★ 327](https://img.shields.io/badge/%E2%98%85-327-0F766E?style=flat-square&labelColor=111827)](https://github.com/selimfirat/pysad/stargazers) |
| [**adaptive-machine-learning/CapyMOA**](https://github.com/adaptive-machine-learning/CapyMOA) | Python streaming ML library wrapping MOA and PyTorch models for prequential evaluation, drift handling, and continual stream learning. | [![★ 154](https://img.shields.io/badge/%E2%98%85-154-0F766E?style=flat-square&labelColor=111827)](https://github.com/adaptive-machine-learning/CapyMOA/stargazers) |

## Datasets & Stream Benchmarks

Real-world drifting streams, temporal-split benchmarks, and synthetic generators commonly used to evaluate TFMs under nonstationary tabular data.

| Benchmark | Type | Focus |
| :--- | :--- | :--- |
| [**USP Data Stream Repository**](https://sites.google.com/view/uspdsrepository) | Real-world streams | Collection of real-world evolving tabular streams (including NOAA Weather, Electricity, Insects, and SmartMeter) used in DualFIFO, MICE, and streaming TFM benchmarks. |
| [**Bank Account Fraud (BAF)**](https://github.com/feedzai/bank-account-fraud) | Drifting fraud streams | Six tabular fraud-detection variants with temporal distribution shifts and severe class imbalance, used to test TFM distillation and coverage policies. |
| [**TabReD**](https://github.com/yandex-research/tabred) | Temporal-split benchmark | Eight industry tabular datasets with chronological train/validation/test splits designed to measure model degradation under temporal shift. |
| [**CaDrift**](https://github.com/eduardovlb/CaDrift) | Synthetic causal generator | Time-dependent structural causal model generator producing controlled abrupt, gradual, and recurring concept drift streams. |
| [**VIGITEL Health Surveillance**](https://doi.org/10.1016/j.imu.2026.101841) | Longitudinal survey | 744,000 Brazilian public-health telephone interviews spanning 2006 to 2023, used to evaluate TabPFN and DR-TabPFN under population drift and feature dropout. |

## Scope and Inclusion Criteria

Every entry directly studies TFMs or tabular in-context learning in at least one of four settings:
- Streaming or prequential learning with bounded context management
- Concept drift, recurring drift, or temporal distribution shift
- Distillation and low-latency deployment of TFMs on drifting streams
- Drifting stream generators, longitudinal benchmarks, or theoretical limits of TFM adaptation

Static-table TFM backbones, vision/audio/video streaming, pure LLM papers, and static domain applications are excluded from the paper tables (core TFM and streaming libraries are listed separately under Open-Source Repositories).

## Data Files

- [`papers.json`](./papers.json): Machine-readable metadata for all papers (title, authors, year, OpenAlex citation count, venue, arXiv ID, DOI, code URL, category, and summary).
- [`repos.json`](./repos.json): Machine-readable metadata for all open-source repositories (slug, URL, GitHub star count, category, and description).
- [`papers.bib`](./papers.bib): BibTeX entries ready for LaTeX, Zotero, or JabRef.

## Weekly Updates

Each Monday, the pipeline tracks forward citations on OpenAlex and the Semantic Scholar Graph API from 13 core seeds plus promoted papers (up to snowball depth 3), refreshes OpenAlex citation counts for all included papers, and updates GitHub star counts for all listed repositories. Paper candidates pass dual-axis keyword filtering and a scope check before entering the tables.

## Contributing

To suggest a missing paper, implementation, or correction, open an issue or pull request following [`CONTRIBUTING.md`](./CONTRIBUTING.md).

## License

This repository is dedicated to the public domain under [CC0 1.0 Universal](./LICENSE).
