<p align="center">
  <img src="./assets/banner.svg" alt="Awesome Streaming TFMs" width="100%">
</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://img.shields.io/badge/awesome-streaming%20TFMs-0F766E?style=flat-square&labelColor=111827" alt="Awesome Streaming TFMs"></a>
  <a href="#papers"><img src="https://img.shields.io/badge/papers-18-0F766E?style=flat-square&labelColor=111827" alt="Papers"></a>
  <a href="#open-source-repositories"><img src="https://img.shields.io/badge/repos-17-0F766E?style=flat-square&labelColor=111827" alt="Open-Source Repositories"></a>
  <a href="#weekly-updates"><img src="https://img.shields.io/badge/updated-2026--12--13-0F766E?style=flat-square&labelColor=111827" alt="Last Updated"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-CC0--1.0-0F766E?style=flat-square&labelColor=111827" alt="License: CC0-1.0"></a>
</p>

A weekly-updated bibliography of research on **Tabular Foundation Models (TFMs)** and **tabular in-context learning** under streaming data, concept drift, temporal distribution shift, and bounded context budgets. Papers within each section are ordered by OpenAlex citation count, and open-source repositories are ordered by GitHub stars.

## Contents

- [Papers](#papers)
  - [Streaming Adaptation & Bounded Context](#streaming-adaptation--bounded-context) (7)
  - [Concept Drift, Recurring Drift & Continual Learning](#concept-drift-recurring-drift--continual-learning) (6)
  - [Distillation & Deployment Under Drift](#distillation--deployment-under-drift) (1)
  - [Benchmarks, Generators & Theory](#benchmarks-generators--theory) (4)
- [Open-Source Repositories](#open-source-repositories) (17)
  - [Paper Implementations](#paper-implementations)
  - [Tabular Foundation Models & Benchmarks](#tabular-foundation-models--benchmarks)
  - [Streaming ML & Concept Drift Frameworks](#streaming-ml--concept-drift-frameworks)
- [Scope and Inclusion Criteria](#scope-and-inclusion-criteria)
- [Data Files and Citation](#data-files-and-citation)
- [Weekly Updates](#weekly-updates)
- [Contributing](#contributing)

## Papers

### Streaming Adaptation & Bounded Context

| Cites | Year | Paper | Authors | Links | Focus |
| :---: | :---: | :--- | :--- | :--- | :--- |
| 19 | 2026 | **In-context Learning of Evolving Data Streams with Tabular Foundational Models**(*ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD)*) | Afonso Lourenço et al. | [arXiv](https://arxiv.org/abs/2502.16840) · [PDF](https://arxiv.org/pdf/2502.16840) | Uses a dual-buffer FIFO context policy for in-context learning on evolving data streams. |
| 3 | 2026 | **Bounded Context Management for Tabular Foundation Models on Stream Learning** | Lee, Jinmo et al. | [arXiv](https://arxiv.org/abs/2606.18677) · [PDF](https://arxiv.org/pdf/2606.18677) · [Code (`★ 7`)](https://github.com/morcellinus/CURE-ICML-FMSD) | Manages fixed-size context windows for TFMs operating on nonstationary data streams. |
| 3 | 2026 | **CRUMB: Efficient Prior Fitted Network Inference via Distributionally Matched Context Batching** | Jamie Heredge et al. | [arXiv](https://arxiv.org/abs/2606.11473) · [PDF](https://arxiv.org/pdf/2606.11473) | Selects distributionally matched context batches to align support sets with shifting streams. |
| 1 | 2026 | **Streaming Hierarchical Inference with Tabular Foundation Models** | Vítor Crista et al. | [arXiv](https://arxiv.org/abs/2609.07956) · [PDF](https://arxiv.org/pdf/2609.07956) | Introduces hierarchical streaming inference to scale TFMs across continuous streams. |
| 0 | 2026 | **Manifold-Aligned In-Context Learning: Hybrid Retrieval-Augmented Tabular Foundation Models for Ambient Intelligence**(*IEEE Internet of Things Journal*) | Baobing Zhang et al. | [DOI](https://doi.org/10.1109/jiot.2026.3720795) · [PDF](https://patrick.holthaus.info/publications/Zhang2026b.pdf) | Combines a recent temporal anchor with NCA manifold retrieval under a fixed context budget on ambient-sensor streams. |
| 0 | 2026 | **Rethinking Tabular Foundation Models On Data Streams** | Nilesh Verma et al. | [arXiv](https://arxiv.org/abs/2610.05352) · [PDF](https://arxiv.org/pdf/2610.05352) | Evaluates TFMs under prequential streaming protocols and identifies latency and adaptation bottlenecks. |
| 0 | 2026 | **Sparse Adaptation for In-Context Learning on Data Streams** | J. Neves et al. | [arXiv](https://arxiv.org/abs/2611.33325) · [PDF](https://arxiv.org/pdf/2611.33325) | Reuses KV-caches between drift events and triggers class-proportional refits via prequential error and online micro-clustering. |

### Concept Drift, Recurring Drift & Continual Learning

| Cites | Year | Paper | Authors | Links | Focus |
| :---: | :---: | :--- | :--- | :--- | :--- |
| 77 | 2024 | **Drift-Resilient TabPFN: In-Context Learning Temporal Distribution Shifts on Tabular Data**(*neural information processing systems*) | Kai Helli et al. | [arXiv](https://arxiv.org/abs/2411.10634) · [PDF](https://arxiv.org/pdf/2411.10634) · [Code (`★ 32`)](https://github.com/automl/Drift-Resilient_TabPFN) | Pretrains TabPFN on synthetic temporal shifts for zero-shot in-context adaptation without parameter updates. |
| 9 | 2026 | **Bridging Streaming Continual Learning via In-Context Large Tabular Models**(*CEUR Workshop Proceedings*) | Afonso Lourenço et al. | [arXiv](https://arxiv.org/abs/2512.11668) · [PDF](https://arxiv.org/pdf/2512.11668) | Applies in-context learning with large tabular models to streaming continual learning without gradient updates. |
| 8 | 2025 | **In-Context Adaptation to Concept Drift for Learned Database Operations**(*International Conference on Machine Learning*) | Jiaqi Zhu et al. | [arXiv](https://arxiv.org/abs/2505.04404) · [PDF](https://arxiv.org/pdf/2505.04404) · [Code (`★ 6`)](https://github.com/zjiaqi725/FLAIR) | Applies in-context adaptation to handle concept drift in learned database components over changing workloads. |
| 7 | 2025 | **Feature-aware Modulation for Learning from Temporal Tabular Data**(*neural information processing systems*) | Hao-Run Cai, Han-Jia Ye | [arXiv](https://arxiv.org/abs/2512.03678) · [PDF](https://arxiv.org/pdf/2512.03678) · [Code (`★ 16`)](https://github.com/LAMDA-Tabular/Tabular-Temporal-Modulation) | Modulates tabular representations at the feature level to track temporal shifts across sequential tables. |
| 1 | 2026 | **Recall or Relearn? A Mixture of In-Context Experts for Recurring Concept Drift** | Zhangkai Wu et al. | [arXiv](https://arxiv.org/abs/2610.36585) · [PDF](https://arxiv.org/pdf/2610.36585) | Uses a mixture of in-context experts to detect recurring concept drift and reuse prior context memories. |
| 0 | 2026 | **NOMADD: Numerical Optimization of Models Adapting to Data Drift** | Swapn Shah, Keith Burghardt | [arXiv](https://arxiv.org/abs/2608.02845) · [PDF](https://arxiv.org/pdf/2608.02845) | Formulates numerical optimization procedures for adapting tabular models under data drift. |

### Distillation & Deployment Under Drift

| Cites | Year | Paper | Authors | Links | Focus |
| :---: | :---: | :--- | :--- | :--- | :--- |
| 0 | 2026 | **Coverage Beats Chronology: Distilling Tabular Foundation Models for Drifting, Rare-Event Financial Risk**(*ACM International Conference on AI in Finance (ICAIF)*) | Tian Qin | [DOI](https://doi.org/10.1145/3858063.3858811) | Distills TabICLv2 into CPU trees on five drifting fraud streams (96% gain retention, 107x batched speedup); target coverage beats forward-chained chronology 6:1 on BAF. |

### Benchmarks, Generators & Theory

| Cites | Year | Paper | Authors | Links | Focus |
| :---: | :---: | :--- | :--- | :--- | :--- |
| 18 | 2025 | **Understanding the Limits of Deep Tabular Methods with Temporal Shift**(*International Conference on Machine Learning*) | Hao-Run Cai, Han-Jia Ye | [arXiv](https://arxiv.org/abs/2502.20260) · [PDF](https://arxiv.org/pdf/2502.20260) · [Code (`★ 15`)](https://github.com/LAMDA-Tabular/Tabular-Temporal-Shift) | Evaluates deep tabular models and TFMs under temporal shift and documents degradation relative to tree baselines. |
| 1 | 2026 | **CaDrift: A Time-dependent Causal Generator of Drifting Data Streams** | Eduardo Victor Lima Barboza et al. | [arXiv](https://arxiv.org/abs/2602.20329) · [PDF](https://arxiv.org/pdf/2602.20329) · [Code (`★ 3`)](https://github.com/eduardovlb/CaDrift) | Generates synthetic drifting data streams from time-dependent structural causal models for benchmarking. |
| 0 | 2026 | **Evaluating temporal robustness of tabular foundation models under real-world population drift in longitudinal health surveillance**(*Informatics in Medicine Unlocked*) | Guilherme Dal Bianco et al. | [DOI](https://doi.org/10.1016/j.imu.2026.101841) | Benchmarks TabPFN, DR-TabPFN, XGBoost, and Adaptive Hoeffding Tree on 744,000 VIGITEL interviews (2006 to 2023) under population drift and feature dropout. |
| 0 | 2026 | **The Anatomy and Boundary of Adaptation under Temporal Tabular Shift** | Tianyu Wang et al. | [arXiv](https://arxiv.org/abs/2609.12136) · [PDF](https://arxiv.org/pdf/2609.12136) | Derives identifiability and projection walls for prequential adaptation of frozen TFMs and tests proxies on eight industrial streams. |

## Open-Source Repositories

Open-source implementations from the included papers alongside core tabular foundation models and streaming frameworks referenced across the literature. Ordered by GitHub stars within each subsection.

### Paper Implementations

| Stars | Repository | Paper | Focus |
| :---: | :--- | :--- | :--- |
| **`★ 32`** | [**automl/Drift-Resilient_TabPFN**](https://github.com/automl/Drift-Resilient_TabPFN) | [Drift-Resilient TabPFN](https://arxiv.org/abs/2411.10634) | Pretrains TabPFN on synthetic temporal shifts for zero-shot in-context adaptation without parameter updates. |
| **`★ 16`** | [**LAMDA-Tabular/Tabular-Temporal-Modulation**](https://github.com/LAMDA-Tabular/Tabular-Temporal-Modulation) | [Feature-aware Modulation](https://arxiv.org/abs/2512.03678) | Modulates tabular representations at the feature level to track temporal shifts across sequential tables. |
| **`★ 15`** | [**LAMDA-Tabular/Tabular-Temporal-Shift**](https://github.com/LAMDA-Tabular/Tabular-Temporal-Shift) | [Limits of Deep Tabular Methods with Temporal Shift](https://arxiv.org/abs/2502.20260) | Evaluates deep tabular models and TFMs under temporal shift and documents degradation relative to tree baselines. |
| **`★ 7`** | [**morcellinus/CURE-ICML-FMSD**](https://github.com/morcellinus/CURE-ICML-FMSD) | [CURE](https://arxiv.org/abs/2606.18677) | Manages fixed-size context windows for TFMs operating on nonstationary data streams. |
| **`★ 6`** | [**zjiaqi725/FLAIR**](https://github.com/zjiaqi725/FLAIR) | [FLAIR](https://arxiv.org/abs/2505.04404) | Applies in-context adaptation to handle concept drift in learned database components over changing workloads. |
| **`★ 3`** | [**eduardovlb/CaDrift**](https://github.com/eduardovlb/CaDrift) | [CaDrift](https://arxiv.org/abs/2602.20329) | Generates synthetic drifting data streams from time-dependent structural causal models for benchmarking. |

### Tabular Foundation Models & Benchmarks

| Stars | Repository | Description |
| :---: | :--- | :--- |
| **`★ 8.6k`** | [**PriorLabs/TabPFN**](https://github.com/PriorLabs/TabPFN) | Prior-data fitted network for zero-shot tabular classification and regression, used as the primary backbone across streaming TFM studies. |
| **`★ 1.5k`** | [**soda-inria/tabicl**](https://github.com/soda-inria/tabicl) | Open tabular foundation model (TabICL / TabICLv2) for scalable in-context learning on large tables and distilled streaming pipelines. |
| **`★ 873`** | [**LAMDA-Tabular/TALENT**](https://github.com/LAMDA-Tabular/TALENT) | Tabular deep learning toolkit and benchmark covering 35+ deep models, TFMs, and temporal-shift evaluation utilities. |
| **`★ 484`** | [**PriorLabs/tabpfn-time-series**](https://github.com/PriorLabs/tabpfn-time-series) | Zero-shot time-series forecasting built on TabPFN via tabular feature representations. |
| **`★ 385`** | [**autogluon/tabarena**](https://github.com/autogluon/tabarena) | Living benchmark for tabular machine learning comparing TFMs, gradient-boosted trees, and neural baselines. |
| **`★ 349`** | [**PriorLabs/tabpfn-extensions**](https://github.com/PriorLabs/tabpfn-extensions) | Community extensions for TabPFN including post-hoc ensembling, interpretability, and adaptation utilities. |
| **`★ 132`** | [**layer6ai-labs/TabDPT-inference**](https://github.com/layer6ai-labs/TabDPT-inference) | Inference code for TabDPT, a tabular foundation model pretrained with retrieval-based in-context learning on real data. |
| **`★ 100`** | [**yandex-research/tabred**](https://github.com/yandex-research/tabred) | Industry-grade tabular benchmark (ICLR 2025) featuring time-based splits to evaluate temporal distribution shift. |

### Streaming ML & Concept Drift Frameworks

| Stars | Repository | Description |
| :---: | :--- | :--- |
| **`★ 6.1k`** | [**online-ml/river**](https://github.com/online-ml/river) | Python library for online machine learning, concept drift detectors (ADWIN, KSWIN, Page-Hinkley), and prequential evaluation. |
| **`★ 671`** | [**Waikato/moa**](https://github.com/Waikato/moa) | Massive Online Analysis framework in Java for evolving data stream mining, drift generators, and prequential benchmarks. |
| **`★ 154`** | [**adaptive-machine-learning/CapyMOA**](https://github.com/adaptive-machine-learning/CapyMOA) | Python streaming ML library wrapping MOA and PyTorch models for prequential evaluation, drift handling, and continual stream learning. |

## Scope and Inclusion Criteria

Every entry directly studies TFMs or tabular in-context learning in at least one of four settings:
- Streaming or prequential learning with bounded context management
- Concept drift, recurring drift, or temporal distribution shift
- Distillation and low-latency deployment of TFMs on drifting streams
- Drifting stream generators, longitudinal benchmarks, or theoretical limits of TFM adaptation

Static-table TFM backbones, vision/audio/video streaming, pure LLM papers, and static domain applications are excluded from the paper tables (core TFM and streaming libraries are listed separately under Open-Source Repositories).

## Data Files and Citation

- [`papers.json`](./papers.json): Machine-readable metadata for all papers (title, authors, year, OpenAlex citation count, venue, arXiv ID, DOI, code URL, category, and summary).
- [`repos.json`](./repos.json): Machine-readable metadata for all open-source repositories (slug, URL, GitHub star count, category, and description).
- [`papers.bib`](./papers.bib): BibTeX entries ready for LaTeX, Zotero, or JabRef.

## Weekly Updates

Each Monday, the pipeline tracks forward citations on OpenAlex and the Semantic Scholar Graph API from 13 core seeds plus promoted papers (up to snowball depth 3), refreshes OpenAlex citation counts for all included papers, and updates GitHub star counts for all listed repositories. Paper candidates pass dual-axis keyword filtering and a scope check before entering the tables.

## Contributing

To suggest a missing paper, implementation, or correction, open an issue or pull request following [`CONTRIBUTING.md`](./CONTRIBUTING.md).

## License

This repository is dedicated to the public domain under [CC0 1.0 Universal](./LICENSE).
