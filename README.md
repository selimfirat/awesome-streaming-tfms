<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
    <img src="./assets/banner-light.svg" alt="Awesome Streaming TFMs" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://img.shields.io/badge/awesome-streaming%20TFMs-0F766E?style=flat-square&labelColor=111827" alt="Awesome Streaming TFMs"></a>
  <a href="#papers"><img src="https://img.shields.io/badge/papers-18-0F766E?style=flat-square&labelColor=111827" alt="Papers"></a>
  <a href="#open-source-repositories"><img src="https://img.shields.io/badge/repos-20-0F766E?style=flat-square&labelColor=111827" alt="Open-Source Repositories"></a>
  <a href="#updates"><img src="https://img.shields.io/badge/updated-2026--12--14-0F766E?style=flat-square&labelColor=111827" alt="Last Updated"></a>
  <a href="https://github.com/selimfirat/awesome-streaming-tfms/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/selimfirat/awesome-streaming-tfms/ci.yml?branch=main&label=checks&style=flat-square&color=0F766E&labelColor=111827" alt="Repo Integrity Checks"></a>
  <a href="https://selimfirat.github.io/awesome-streaming-tfms/"><img src="https://img.shields.io/badge/explorer-live-0F766E?style=flat-square&labelColor=111827" alt="Interactive Explorer"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-CC0--1.0-0F766E?style=flat-square&labelColor=111827" alt="License: CC0-1.0"></a>
</p>

Weekly-updated list of papers, benchmarks, and repositories on **Tabular Foundation Models (TFMs)** for data streams, concept drift, and temporal shift.

## Contents

- [Papers](#papers)
  - [Streaming Adaptation & Bounded Context](#streaming-adaptation-bounded-context) (7)
  - [Concept Drift, Recurring Drift & Continual Learning](#concept-drift-recurring-drift-continual-learning) (6)
  - [Distillation & Deployment Under Drift](#distillation-deployment-under-drift) (1)
  - [Benchmarks, Generators & Theory](#benchmarks-generators-theory) (4)
- [Open-Source Repositories](#open-source-repositories) (20)
  - [Paper Implementations](#paper-implementations)
  - [Tabular Foundation Models & Benchmarks](#tabular-foundation-models-benchmarks)
  - [Streaming ML & Concept Drift Frameworks](#streaming-ml-concept-drift-frameworks)
- [Datasets & Benchmarks](#datasets--benchmarks) (5)
- [Scope and Inclusion Criteria](#scope-and-inclusion-criteria)
- [FAQ](#faq)
- [Related Lists](#related-lists)
- [Data Files & AI Agents](#data-files--ai-agents)
- [Updates](#updates)
- [Contributing](#contributing)

## Papers

### Streaming Adaptation & Bounded Context

| Paper | Venue | Focus | Links | Year | Cites |
| :--- | :---: | :--- | :--- | :---: | :---: |
| [**In-context Learning of Evolving Data Streams with Tabular Foundational Models**](https://doi.org/10.1145/3770854.3780305) | KDD | Uses a dual-buffer FIFO context policy for in-context learning on evolving data streams. | [![DOI](https://img.shields.io/badge/DOI-1D4ED8?style=flat-square&logo=doi&logoColor=white)](https://doi.org/10.1145/3770854.3780305) [![arXiv](https://img.shields.io/badge/arXiv-B31B1B?style=flat-square&logo=arxiv&logoColor=white)](https://arxiv.org/abs/2502.16840) [![PDF](https://img.shields.io/badge/PDF-B45309?style=flat-square&logo=readthedocs&logoColor=white)](https://arxiv.org/pdf/2502.16840) | <a><img src="https://img.shields.io/badge/2026-111827?style=flat-square" alt="2026"></a> | <a><img src="https://img.shields.io/badge/19-0F766E?style=flat-square" alt="19"></a> |
| [**Bounded Context Management for Tabular Foundation Models on Stream Learning**](https://arxiv.org/abs/2606.18677) | arXiv | Manages fixed-size context windows for TFMs operating on nonstationary data streams. | [![arXiv](https://img.shields.io/badge/arXiv-B31B1B?style=flat-square&logo=arxiv&logoColor=white)](https://arxiv.org/abs/2606.18677) [![PDF](https://img.shields.io/badge/PDF-B45309?style=flat-square&logo=readthedocs&logoColor=white)](https://arxiv.org/pdf/2606.18677) [![Code](https://img.shields.io/badge/Code-334155?style=flat-square&logo=github&logoColor=white)](https://github.com/morcellinus/CURE-ICML-FMSD) | <a><img src="https://img.shields.io/badge/2026-111827?style=flat-square" alt="2026"></a> | <a><img src="https://img.shields.io/badge/3-0F766E?style=flat-square" alt="3"></a> |
| [**CRUMB: Efficient Prior Fitted Network Inference via Distributionally Matched Context Batching**](https://arxiv.org/abs/2606.11473) | arXiv | Selects distributionally matched context batches to align support sets with shifting streams. | [![arXiv](https://img.shields.io/badge/arXiv-B31B1B?style=flat-square&logo=arxiv&logoColor=white)](https://arxiv.org/abs/2606.11473) [![PDF](https://img.shields.io/badge/PDF-B45309?style=flat-square&logo=readthedocs&logoColor=white)](https://arxiv.org/pdf/2606.11473) | <a><img src="https://img.shields.io/badge/2026-111827?style=flat-square" alt="2026"></a> | <a><img src="https://img.shields.io/badge/3-0F766E?style=flat-square" alt="3"></a> |
| [**Streaming Hierarchical Inference with Tabular Foundation Models**](https://arxiv.org/abs/2609.07956) | arXiv | Introduces hierarchical streaming inference to scale TFMs across continuous streams. | [![arXiv](https://img.shields.io/badge/arXiv-B31B1B?style=flat-square&logo=arxiv&logoColor=white)](https://arxiv.org/abs/2609.07956) [![PDF](https://img.shields.io/badge/PDF-B45309?style=flat-square&logo=readthedocs&logoColor=white)](https://arxiv.org/pdf/2609.07956) | <a><img src="https://img.shields.io/badge/2026-111827?style=flat-square" alt="2026"></a> | <a><img src="https://img.shields.io/badge/1-0F766E?style=flat-square" alt="1"></a> |
| [**Manifold-Aligned In-Context Learning: Hybrid Retrieval-Augmented Tabular Foundation Models for Ambient Intelligence**](https://doi.org/10.1109/jiot.2026.3720795) | IEEE IoTJ | Combines a recent temporal anchor with NCA manifold retrieval under a fixed context budget on ambient-sensor streams. | [![DOI](https://img.shields.io/badge/DOI-1D4ED8?style=flat-square&logo=doi&logoColor=white)](https://doi.org/10.1109/jiot.2026.3720795) [![PDF](https://img.shields.io/badge/PDF-B45309?style=flat-square&logo=readthedocs&logoColor=white)](https://patrick.holthaus.info/publications/Zhang2026b.pdf) | <a><img src="https://img.shields.io/badge/2026-111827?style=flat-square" alt="2026"></a> | <a><img src="https://img.shields.io/badge/0-374151?style=flat-square" alt="0"></a> |
| [**Rethinking Tabular Foundation Models On Data Streams**](https://arxiv.org/abs/2610.05352) | arXiv | Evaluates TFMs under prequential streaming protocols and identifies latency and adaptation bottlenecks. | [![arXiv](https://img.shields.io/badge/arXiv-B31B1B?style=flat-square&logo=arxiv&logoColor=white)](https://arxiv.org/abs/2610.05352) [![PDF](https://img.shields.io/badge/PDF-B45309?style=flat-square&logo=readthedocs&logoColor=white)](https://arxiv.org/pdf/2610.05352) [![Code](https://img.shields.io/badge/Code-334155?style=flat-square&logo=github&logoColor=white)](https://github.com/TechyNilesh/StreamTFM-Study) | <a><img src="https://img.shields.io/badge/2026-111827?style=flat-square" alt="2026"></a> | <a><img src="https://img.shields.io/badge/0-374151?style=flat-square" alt="0"></a> |
| [**Sparse Adaptation for In-Context Learning on Data Streams**](https://arxiv.org/abs/2611.33325) | arXiv | Reuses KV-caches between drift events and triggers class-proportional refits via prequential error and online micro-clustering. | [![arXiv](https://img.shields.io/badge/arXiv-B31B1B?style=flat-square&logo=arxiv&logoColor=white)](https://arxiv.org/abs/2611.33325) [![PDF](https://img.shields.io/badge/PDF-B45309?style=flat-square&logo=readthedocs&logoColor=white)](https://arxiv.org/pdf/2611.33325) | <a><img src="https://img.shields.io/badge/2026-111827?style=flat-square" alt="2026"></a> | <a><img src="https://img.shields.io/badge/0-374151?style=flat-square" alt="0"></a> |

### Concept Drift, Recurring Drift & Continual Learning

| Paper | Venue | Focus | Links | Year | Cites |
| :--- | :---: | :--- | :--- | :---: | :---: |
| [**Drift-Resilient TabPFN: In-Context Learning Temporal Distribution Shifts on Tabular Data**](https://doi.org/10.52202/079017-3134) | NeurIPS | Pretrains TabPFN on synthetic temporal shifts for zero-shot in-context adaptation without parameter updates. | [![DOI](https://img.shields.io/badge/DOI-1D4ED8?style=flat-square&logo=doi&logoColor=white)](https://doi.org/10.52202/079017-3134) [![arXiv](https://img.shields.io/badge/arXiv-B31B1B?style=flat-square&logo=arxiv&logoColor=white)](https://arxiv.org/abs/2411.10634) [![PDF](https://img.shields.io/badge/PDF-B45309?style=flat-square&logo=readthedocs&logoColor=white)](https://arxiv.org/pdf/2411.10634) [![Code](https://img.shields.io/badge/Code-334155?style=flat-square&logo=github&logoColor=white)](https://github.com/automl/Drift-Resilient_TabPFN) | <a><img src="https://img.shields.io/badge/2024-111827?style=flat-square" alt="2024"></a> | <a><img src="https://img.shields.io/badge/77-0F766E?style=flat-square" alt="77"></a> |
| [**Bridging Streaming Continual Learning via In-Context Large Tabular Models**](https://arxiv.org/abs/2512.11668) | CEUR Workshop Proceedings | Applies in-context learning with large tabular models to streaming continual learning without gradient updates. | [![arXiv](https://img.shields.io/badge/arXiv-B31B1B?style=flat-square&logo=arxiv&logoColor=white)](https://arxiv.org/abs/2512.11668) [![PDF](https://img.shields.io/badge/PDF-B45309?style=flat-square&logo=readthedocs&logoColor=white)](https://arxiv.org/pdf/2512.11668) [![Code](https://img.shields.io/badge/Code-334155?style=flat-square&logo=github&logoColor=white)](https://github.com/wenboxia/tabular-fm-temporal-shifts) | <a><img src="https://img.shields.io/badge/2026-111827?style=flat-square" alt="2026"></a> | <a><img src="https://img.shields.io/badge/9-0F766E?style=flat-square" alt="9"></a> |
| [**In-Context Adaptation to Concept Drift for Learned Database Operations**](https://arxiv.org/abs/2505.04404) | ICML | Applies in-context adaptation to handle concept drift in learned database components over changing workloads. | [![arXiv](https://img.shields.io/badge/arXiv-B31B1B?style=flat-square&logo=arxiv&logoColor=white)](https://arxiv.org/abs/2505.04404) [![PDF](https://img.shields.io/badge/PDF-B45309?style=flat-square&logo=readthedocs&logoColor=white)](https://arxiv.org/pdf/2505.04404) [![Code](https://img.shields.io/badge/Code-334155?style=flat-square&logo=github&logoColor=white)](https://github.com/zjiaqi725/FLAIR) | <a><img src="https://img.shields.io/badge/2025-111827?style=flat-square" alt="2025"></a> | <a><img src="https://img.shields.io/badge/8-0F766E?style=flat-square" alt="8"></a> |
| [**Feature-aware Modulation for Learning from Temporal Tabular Data**](https://doi.org/10.52202/085713-5050) | NeurIPS | Modulates tabular representations at the feature level to track temporal shifts across sequential tables. | [![DOI](https://img.shields.io/badge/DOI-1D4ED8?style=flat-square&logo=doi&logoColor=white)](https://doi.org/10.52202/085713-5050) [![arXiv](https://img.shields.io/badge/arXiv-B31B1B?style=flat-square&logo=arxiv&logoColor=white)](https://arxiv.org/abs/2512.03678) [![PDF](https://img.shields.io/badge/PDF-B45309?style=flat-square&logo=readthedocs&logoColor=white)](https://arxiv.org/pdf/2512.03678) [![Code](https://img.shields.io/badge/Code-334155?style=flat-square&logo=github&logoColor=white)](https://github.com/LAMDA-Tabular/Tabular-Temporal-Modulation) | <a><img src="https://img.shields.io/badge/2025-111827?style=flat-square" alt="2025"></a> | <a><img src="https://img.shields.io/badge/7-0F766E?style=flat-square" alt="7"></a> |
| [**Recall or Relearn? A Mixture of In-Context Experts for Recurring Concept Drift**](https://arxiv.org/abs/2610.36585) | arXiv | Uses a mixture of in-context experts to detect recurring concept drift and reuse prior context memories. | [![arXiv](https://img.shields.io/badge/arXiv-B31B1B?style=flat-square&logo=arxiv&logoColor=white)](https://arxiv.org/abs/2610.36585) [![PDF](https://img.shields.io/badge/PDF-B45309?style=flat-square&logo=readthedocs&logoColor=white)](https://arxiv.org/pdf/2610.36585) [![Code](https://img.shields.io/badge/Code-334155?style=flat-square&logo=github&logoColor=white)](https://github.com/wenboxia/tabular-fm-temporal-shifts) | <a><img src="https://img.shields.io/badge/2026-111827?style=flat-square" alt="2026"></a> | <a><img src="https://img.shields.io/badge/1-0F766E?style=flat-square" alt="1"></a> |
| [**NOMADD: Numerical Optimization of Models Adapting to Data Drift**](https://arxiv.org/abs/2608.02845) | arXiv | Formulates numerical optimization procedures for adapting tabular models under data drift. | [![arXiv](https://img.shields.io/badge/arXiv-B31B1B?style=flat-square&logo=arxiv&logoColor=white)](https://arxiv.org/abs/2608.02845) [![PDF](https://img.shields.io/badge/PDF-B45309?style=flat-square&logo=readthedocs&logoColor=white)](https://arxiv.org/pdf/2608.02845) | <a><img src="https://img.shields.io/badge/2026-111827?style=flat-square" alt="2026"></a> | <a><img src="https://img.shields.io/badge/0-374151?style=flat-square" alt="0"></a> |

### Distillation & Deployment Under Drift

| Paper | Venue | Focus | Links | Year | Cites |
| :--- | :---: | :--- | :--- | :---: | :---: |
| [**Coverage Beats Chronology: Distilling Tabular Foundation Models for Drifting, Rare-Event Financial Risk**](https://doi.org/10.1145/3858063.3858811) | ICAIF | Distills TabICLv2 into CPU trees on five drifting fraud streams (96% gain retention, 107x batched speedup); target coverage beats forward-chained chronology 6:1 on BAF. | [![DOI](https://img.shields.io/badge/DOI-1D4ED8?style=flat-square&logo=doi&logoColor=white)](https://doi.org/10.1145/3858063.3858811) | <a><img src="https://img.shields.io/badge/2026-111827?style=flat-square" alt="2026"></a> | <a><img src="https://img.shields.io/badge/0-374151?style=flat-square" alt="0"></a> |

### Benchmarks, Generators & Theory

| Paper | Venue | Focus | Links | Year | Cites |
| :--- | :---: | :--- | :--- | :---: | :---: |
| [**Understanding the Limits of Deep Tabular Methods with Temporal Shift**](https://arxiv.org/abs/2502.20260) | ICML | Evaluates deep tabular models and TFMs under temporal shift and documents degradation relative to tree baselines. | [![arXiv](https://img.shields.io/badge/arXiv-B31B1B?style=flat-square&logo=arxiv&logoColor=white)](https://arxiv.org/abs/2502.20260) [![PDF](https://img.shields.io/badge/PDF-B45309?style=flat-square&logo=readthedocs&logoColor=white)](https://arxiv.org/pdf/2502.20260) [![Code](https://img.shields.io/badge/Code-334155?style=flat-square&logo=github&logoColor=white)](https://github.com/LAMDA-Tabular/Tabular-Temporal-Shift) | <a><img src="https://img.shields.io/badge/2025-111827?style=flat-square" alt="2025"></a> | <a><img src="https://img.shields.io/badge/18-0F766E?style=flat-square" alt="18"></a> |
| [**CaDrift: A Time-dependent Causal Generator of Drifting Data Streams**](https://arxiv.org/abs/2602.20329) | arXiv | Generates synthetic drifting data streams from time-dependent structural causal models for benchmarking. | [![arXiv](https://img.shields.io/badge/arXiv-B31B1B?style=flat-square&logo=arxiv&logoColor=white)](https://arxiv.org/abs/2602.20329) [![PDF](https://img.shields.io/badge/PDF-B45309?style=flat-square&logo=readthedocs&logoColor=white)](https://arxiv.org/pdf/2602.20329) [![Code](https://img.shields.io/badge/Code-334155?style=flat-square&logo=github&logoColor=white)](https://github.com/eduardovlb/CaDrift) | <a><img src="https://img.shields.io/badge/2026-111827?style=flat-square" alt="2026"></a> | <a><img src="https://img.shields.io/badge/1-0F766E?style=flat-square" alt="1"></a> |
| [**Evaluating temporal robustness of tabular foundation models under real-world population drift in longitudinal health surveillance**](https://doi.org/10.1016/j.imu.2026.101841) | Informatics in Medicine Unlocked | Benchmarks TabPFN, DR-TabPFN, XGBoost, and Adaptive Hoeffding Tree on 744,000 VIGITEL interviews (2006 to 2023) under population drift and feature dropout. | [![DOI](https://img.shields.io/badge/DOI-1D4ED8?style=flat-square&logo=doi&logoColor=white)](https://doi.org/10.1016/j.imu.2026.101841) | <a><img src="https://img.shields.io/badge/2026-111827?style=flat-square" alt="2026"></a> | <a><img src="https://img.shields.io/badge/0-374151?style=flat-square" alt="0"></a> |
| [**The Anatomy and Boundary of Adaptation under Temporal Tabular Shift**](https://arxiv.org/abs/2609.12136) | arXiv | Derives identifiability and projection walls for prequential adaptation of frozen TFMs and tests proxies on eight industrial streams. | [![arXiv](https://img.shields.io/badge/arXiv-B31B1B?style=flat-square&logo=arxiv&logoColor=white)](https://arxiv.org/abs/2609.12136) [![PDF](https://img.shields.io/badge/PDF-B45309?style=flat-square&logo=readthedocs&logoColor=white)](https://arxiv.org/pdf/2609.12136) | <a><img src="https://img.shields.io/badge/2026-111827?style=flat-square" alt="2026"></a> | <a><img src="https://img.shields.io/badge/0-374151?style=flat-square" alt="0"></a> |

## Open-Source Repositories

Official paper implementations and core open-source libraries ordered by GitHub stars within each subsection.

### Paper Implementations

| Repository | Paper | Focus | Stars |
| :--- | :--- | :--- | :---: |
| [**automl/Drift-Resilient_TabPFN**](https://github.com/automl/Drift-Resilient_TabPFN) | [Drift-Resilient TabPFN](https://arxiv.org/abs/2411.10634) | Pretrains TabPFN on synthetic temporal shifts for zero-shot in-context adaptation without parameter updates. | <a><img src="https://img.shields.io/badge/%E2%98%85-32-0F766E?style=flat-square&labelColor=111827" alt="★ 32"></a> |
| [**LAMDA-Tabular/Tabular-Temporal-Modulation**](https://github.com/LAMDA-Tabular/Tabular-Temporal-Modulation) | [Feature-aware Modulation](https://arxiv.org/abs/2512.03678) | Modulates tabular representations at the feature level to track temporal shifts across sequential tables. | <a><img src="https://img.shields.io/badge/%E2%98%85-16-0F766E?style=flat-square&labelColor=111827" alt="★ 16"></a> |
| [**LAMDA-Tabular/Tabular-Temporal-Shift**](https://github.com/LAMDA-Tabular/Tabular-Temporal-Shift) | [Limits of Deep Tabular Methods with Temporal Shift](https://arxiv.org/abs/2502.20260) | Evaluates deep tabular models and TFMs under temporal shift and documents degradation relative to tree baselines. | <a><img src="https://img.shields.io/badge/%E2%98%85-15-0F766E?style=flat-square&labelColor=111827" alt="★ 15"></a> |
| [**morcellinus/CURE-ICML-FMSD**](https://github.com/morcellinus/CURE-ICML-FMSD) | [CURE](https://arxiv.org/abs/2606.18677) | Manages fixed-size context windows for TFMs operating on nonstationary data streams. | <a><img src="https://img.shields.io/badge/%E2%98%85-7-0F766E?style=flat-square&labelColor=111827" alt="★ 7"></a> |
| [**zjiaqi725/FLAIR**](https://github.com/zjiaqi725/FLAIR) | [FLAIR](https://arxiv.org/abs/2505.04404) | Applies in-context adaptation to handle concept drift in learned database components over changing workloads. | <a><img src="https://img.shields.io/badge/%E2%98%85-6-0F766E?style=flat-square&labelColor=111827" alt="★ 6"></a> |
| [**eduardovlb/CaDrift**](https://github.com/eduardovlb/CaDrift) | [CaDrift](https://arxiv.org/abs/2602.20329) | Generates synthetic drifting data streams from time-dependent structural causal models for benchmarking. | <a><img src="https://img.shields.io/badge/%E2%98%85-3-0F766E?style=flat-square&labelColor=111827" alt="★ 3"></a> |
| [**wenboxia/tabular-fm-temporal-shifts**](https://github.com/wenboxia/tabular-fm-temporal-shifts) | [Bridging Streaming Continual Learning](https://arxiv.org/abs/2512.11668) | Applies in-context learning with large tabular models to streaming continual learning without gradient updates. | <a><img src="https://img.shields.io/badge/%E2%98%85-2-0F766E?style=flat-square&labelColor=111827" alt="★ 2"></a> |

### Tabular Foundation Models & Benchmarks

| Repository | Description | Stars |
| :--- | :--- | :---: |
| [**PriorLabs/TabPFN**](https://github.com/PriorLabs/TabPFN) | Prior-data fitted network for zero-shot tabular classification and regression, used as the primary backbone across streaming TFM studies. | <a><img src="https://img.shields.io/badge/%E2%98%85-8.6k-0F766E?style=flat-square&labelColor=111827" alt="★ 8.6k"></a> |
| [**soda-inria/tabicl**](https://github.com/soda-inria/tabicl) | Open tabular foundation model (TabICL / TabICLv2) for scalable in-context learning on large tables and distilled streaming pipelines. | <a><img src="https://img.shields.io/badge/%E2%98%85-1.5k-0F766E?style=flat-square&labelColor=111827" alt="★ 1.5k"></a> |
| [**LAMDA-Tabular/TALENT**](https://github.com/LAMDA-Tabular/TALENT) | Tabular deep learning toolkit and benchmark covering 35+ deep models, TFMs, and temporal-shift evaluation utilities. | <a><img src="https://img.shields.io/badge/%E2%98%85-873-0F766E?style=flat-square&labelColor=111827" alt="★ 873"></a> |
| [**NVIDIA/structured-data-models**](https://github.com/NVIDIA/structured-data-models) | NVIDIA's collection of foundation models and tools for structured and tabular data. | <a><img src="https://img.shields.io/badge/%E2%98%85-567-0F766E?style=flat-square&labelColor=111827" alt="★ 567"></a> |
| [**PriorLabs/tabpfn-time-series**](https://github.com/PriorLabs/tabpfn-time-series) | Zero-shot time-series forecasting built on TabPFN via tabular feature representations. | <a><img src="https://img.shields.io/badge/%E2%98%85-484-0F766E?style=flat-square&labelColor=111827" alt="★ 484"></a> |
| [**autogluon/tabarena**](https://github.com/autogluon/tabarena) | Living benchmark for tabular machine learning comparing TFMs, gradient-boosted trees, and neural baselines. | <a><img src="https://img.shields.io/badge/%E2%98%85-385-0F766E?style=flat-square&labelColor=111827" alt="★ 385"></a> |
| [**PriorLabs/tabpfn-extensions**](https://github.com/PriorLabs/tabpfn-extensions) | Community extensions for TabPFN including post-hoc ensembling, interpretability, and adaptation utilities. | <a><img src="https://img.shields.io/badge/%E2%98%85-349-0F766E?style=flat-square&labelColor=111827" alt="★ 349"></a> |
| [**layer6ai-labs/TabDPT-inference**](https://github.com/layer6ai-labs/TabDPT-inference) | Inference code for TabDPT, a tabular foundation model pretrained with retrieval-based in-context learning on real data. | <a><img src="https://img.shields.io/badge/%E2%98%85-132-0F766E?style=flat-square&labelColor=111827" alt="★ 132"></a> |
| [**yandex-research/tabred**](https://github.com/yandex-research/tabred) | Industry-grade tabular benchmark (ICLR 2025) featuring time-based splits to evaluate temporal distribution shift. | <a><img src="https://img.shields.io/badge/%E2%98%85-100-0F766E?style=flat-square&labelColor=111827" alt="★ 100"></a> |

### Streaming ML & Concept Drift Frameworks

| Repository | Description | Stars |
| :--- | :--- | :---: |
| [**online-ml/river**](https://github.com/online-ml/river) | Python library for online machine learning, concept drift detectors (ADWIN, KSWIN, Page-Hinkley), and prequential evaluation. | <a><img src="https://img.shields.io/badge/%E2%98%85-6.2k-0F766E?style=flat-square&labelColor=111827" alt="★ 6.2k"></a> |
| [**Waikato/moa**](https://github.com/Waikato/moa) | Massive Online Analysis framework in Java for evolving data stream mining, drift generators, and prequential benchmarks. | <a><img src="https://img.shields.io/badge/%E2%98%85-671-0F766E?style=flat-square&labelColor=111827" alt="★ 671"></a> |
| [**selimfirat/pysad**](https://github.com/selimfirat/pysad) | Python framework for streaming anomaly detection with 50+ online univariate and multivariate detectors, drift handling, probability calibration, and prequential evaluation. | <a><img src="https://img.shields.io/badge/%E2%98%85-328-0F766E?style=flat-square&labelColor=111827" alt="★ 328"></a> |
| [**adaptive-machine-learning/CapyMOA**](https://github.com/adaptive-machine-learning/CapyMOA) | Python streaming ML library wrapping MOA and PyTorch models for prequential evaluation, drift handling, and continual stream learning. | <a><img src="https://img.shields.io/badge/%E2%98%85-154-0F766E?style=flat-square&labelColor=111827" alt="★ 154"></a> |

## Datasets & Benchmarks

| Benchmark | Type | Focus |
| :--- | :--- | :--- |
| [**USP Data Stream Repository**](https://sites.google.com/view/uspdsrepository) | Real-world streams | Collection of real-world evolving tabular streams (including NOAA Weather, Electricity, Insects, and SmartMeter) used in DualFIFO, MICE, and streaming TFM benchmarks. |
| [**Bank Account Fraud (BAF)**](https://github.com/feedzai/bank-account-fraud) | Drifting fraud streams | Six tabular fraud-detection variants with temporal distribution shifts and severe class imbalance, used to test TFM distillation and coverage policies. |
| [**TabReD**](https://github.com/yandex-research/tabred) | Temporal-split benchmark | Eight industry tabular datasets with chronological train/validation/test splits designed to measure model degradation under temporal shift. |
| [**CaDrift**](https://github.com/eduardovlb/CaDrift) | Synthetic causal generator | Time-dependent structural causal model generator producing controlled abrupt, gradual, and recurring concept drift streams. |
| [**VIGITEL Health Surveillance**](https://doi.org/10.1016/j.imu.2026.101841) | Longitudinal survey | 744,000 Brazilian public-health telephone interviews spanning 2006 to 2023, used to evaluate TabPFN and DR-TabPFN under population drift and feature dropout. |

## Scope and Inclusion Criteria

Included entries directly study at least one of the following areas:
- Streaming or prequential learning with bounded context management
- Concept drift, recurring drift, or temporal distribution shift
- Distillation and low-latency deployment of TFMs on drifting streams
- Drifting stream generators, longitudinal benchmarks, or theoretical limits of TFM adaptation

Static i.i.d. tabular benchmarks without streaming, concept drift, or temporal shift mechanisms are excluded from the paper tables.

## FAQ

**What is a streaming tabular foundation model (streaming TFM)?**  
A streaming TFM applies in-context tabular foundation models such as TabPFN, TabICL, or TabDPT to sequential data streams under bounded context windows, label delay, and concept drift.

**How do streaming TFMs adapt to concept drift without full retraining?**  
Current methods update the in-context support set via sliding or drift-triggered windows, modulate temporal embeddings, use causal or synthetic drift priors, or distill TFM predictions into fast online learners.

**Where can scripts and AI agents read the structured catalog?**  
Use llms.txt for an agent index, llms-full.txt for a single-file badge-free Markdown digest, catalog.jsonld for Schema.org linked data, papers.json and repos.json for JSON arrays, or papers.bib for BibTeX.

## Related Lists

- [**Awesome Streaming Anomaly Detection**](https://github.com/selimfirat/awesome-streaming-anomaly-detection): Curated research papers, benchmarks, and open-source repositories on streaming and online anomaly detection.

## Data Files & AI Agents

- [`llms.txt`](./llms.txt): Concise index following the `llmstxt.org` specification for AI agents and RAG pipelines.
- [`llms-full.txt`](./llms-full.txt): Complete, badge-free single-file Markdown digest of every paper, repository, benchmark, and FAQ.
- [`catalog.jsonld`](./catalog.jsonld): Schema.org JSON-LD graph (`Dataset`, `ScholarlyArticle`, `SoftwareSourceCode`, `FAQPage`).
- [`papers.json`](./papers.json): Machine-readable metadata for all papers (title, authors, year, OpenAlex citation count, venue, arXiv ID, DOI, code URL, category, and summary).
- [`repos.json`](./repos.json): Machine-readable metadata for all open-source repositories (slug, URL, GitHub star count, category, and description).
- [`papers.bib`](./papers.bib): BibTeX entries ready for LaTeX, Zotero, or JabRef.
- [`feed.xml`](./feed.xml): Atom 1.0 feed of newly added papers for RSS readers and Zotero.

## Updates

Citation counts (OpenAlex), repository star counts (GitHub), and newly published implementations are refreshed automatically on a recurring schedule, with structural and link integrity verified via `scripts/validate_catalog.py`.

## Contributing

To suggest a missing paper, implementation, or correction, open an issue or pull request following [`CONTRIBUTING.md`](./CONTRIBUTING.md).

## License

This repository is dedicated to the public domain under [CC0 1.0 Universal](./LICENSE).
