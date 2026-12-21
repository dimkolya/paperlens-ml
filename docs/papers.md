# Статьи в PaperLens

В каталоге 526 работ. В PDF 12 116 страниц. Из текста получено 46 560 фрагментов.

Подборка объединяет основополагающие работы, сравнения методов и описания экспериментов. Для отбора статей и проверки метаданных использовался Codex. Год соответствует первой публикации на arXiv. Ссылка указывает версию, которую использует приложение. В таблицах указаны сокращённые сведения об авторах. Полный состав доступен по ссылке на статью.

Заголовки, номера версий и SHA-256 находятся в [papers.json](../papers.json). Для локальной установки PDF запрашиваются напрямую с arXiv. Изменения на сайте после формирования каталога автоматически не подменяют сохранённые версии. Темы в этом документе помогают ориентироваться в списке. Поиск самостоятельно выбирает источники из всей доступной базы.

## С чего начать

Для примера про оптимизатор полезно сопоставить три работы.

- **Optimizers for Diffusion Models: A Controlled Benchmark** ([2609.23055v1](https://arxiv.org/abs/2609.23055v1)). Сравнение семи оптимизаторов в четырёх постановках. Обсуждение выбора на странице 9.
- **Scalable Diffusion Models with Transformers** ([2212.09748v2](https://arxiv.org/abs/2212.09748v2)). Исходный пример обучения трансформера для диффузии. Выбор оптимизатора и параметры на страницах 5–6.
- **Scaling Muon for Diffusion Transformers** ([2608.20818v3](https://arxiv.org/abs/2608.20818v3)). Сопоставление качества генерации и затрат по времени на странице 7.

## Состав подборки

Тема | Статей | Страниц PDF
--- | ---: | ---:
Диффузионные модели | 94 | 2164
Поиск и RAG | 74 | 1180
Языковые модели | 70 | 2269
Компьютерное зрение | 63 | 991
Оптимизация | 49 | 1213
Адаптация | 30 | 1020
Генеративные модели | 21 | 426
Мультимодальные модели | 20 | 510
Обучение с подкреплением | 18 | 318
Эффективное обучение | 18 | 346
Квантизация и инференс | 17 | 276
Оценка и рассуждения | 15 | 517
Классические методы и оценка | 14 | 339
Диффузионные языковые модели | 13 | 346
Графовые модели | 10 | 201
**Всего** | **526** | **12116**

## Диффузионные модели

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**AdaptiveLoad**. AdaptiveLoad: Towards Efficient Video Diffusion Transformer Training | Guo et al. | 2026 | [2605.17923v1](https://arxiv.org/abs/2605.17923v1) | 10
**Adjoint Matching**. Efficient Adjoint Matching for Fine-tuning Diffusion Models | Shin et al. | 2026 | [2605.11480v3](https://arxiv.org/abs/2605.11480v3) | 22
**Conditioning Noise**. Conditioning noise is a free regularizer for LoRA fine-tuning: no pathology encoder required for diffusion-based artifact detection in histopathology | Moutselos & Maglogiannis | 2026 | [2609.16032v1](https://arxiv.org/abs/2609.16032v1) | 23
**Diffusion LoRA Ranks**. Understanding LoRA Rank Trade-offs in Diffusion Model Fine-Tuning | Khazrak et al. | 2026 | [2609.10656v1](https://arxiv.org/abs/2609.10656v1) | 13
**Diffusion Optimizers**. Optimizers for Diffusion Models: A Controlled Benchmark | Bolatov et al. | 2026 | [2609.23055v1](https://arxiv.org/abs/2609.23055v1) | 25
**DiT Muon**. Scaling Muon for Diffusion Transformers | Li et al. | 2026 | [2608.20818v3](https://arxiv.org/abs/2608.20818v3) | 29
**FourTune**. FourTune: Towards Fully 4-Bit Efficient Post-Training for Diffusion Models | Xue et al. | 2026 | [2607.05711v1](https://arxiv.org/abs/2607.05711v1) | 13
**Ortho-Hydra**. Ortho-Hydra: Orthogonalized Experts for DiT LoRA | Ji | 2026 | [2605.03252v1](https://arxiv.org/abs/2605.03252v1) | 8
**CDM-QTA**. CDM-QTA: Quantized Training Acceleration for Efficient LoRA Fine-Tuning of Diffusion Model | Lu et al. | 2025 | [2504.07998v1](https://arxiv.org/abs/2504.07998v1) | 5
**DEFT**. DEFT: Decompositional Efficient Fine-Tuning for Text-to-Image Models | Kumar et al. | 2025 | [2509.22793v1](https://arxiv.org/abs/2509.22793v1) | 21
**DSV**. DSV: Exploiting Dynamic Sparsity to Accelerate Large-Scale Video DiT Training | Tan et al. | 2025 | [2502.07590v3](https://arxiv.org/abs/2502.07590v3) | 14
**Flow Optimizers**. Optimization Benchmark for Diffusion Models on Dynamical Systems | Schaipp | 2025 | [2510.19376v1](https://arxiv.org/abs/2510.19376v1) | 19
**Half-Order Fine-Tuning**. Half-order Fine-Tuning for Diffusion Model: A Recursive Likelihood Ratio Optimizer | Ren et al. | 2025 | [2502.00639v3](https://arxiv.org/abs/2502.00639v3) | 27
**MeanFlow**. Mean Flows for One-step Generative Modeling | Geng et al. | 2025 | [2505.13447v1](https://arxiv.org/abs/2505.13447v1) | 16
**Mix-Opt**. Mix-Opt: Mixed Optimization for Memory-Efficient Personalization of Text-to-Image Diffusion Models | Choi et al. | 2025 | [2507.10029v3](https://arxiv.org/abs/2507.10029v3) | 17
**SiD**. Few-Step Diffusion via Score identity Distillation | Zhou et al. | 2025 | [2505.12674v1](https://arxiv.org/abs/2505.12674v1) | 33
**TimeStep Master**. TimeStep Master: Asymmetrical Mixture of Timestep LoRA Experts for Versatile and Efficient Diffusion Models in Vision | Zhuang et al. | 2025 | [2503.07416v1](https://arxiv.org/abs/2503.07416v1) | 17
**Continuous Consistency**. Simplifying, Stabilizing and Scaling Continuous-Time Consistency Models | Lu & Song | 2024 | [2410.11081v2](https://arxiv.org/abs/2410.11081v2) | 39
**DMD2**. Improved Distribution Matching Distillation for Fast Image Synthesis | Yin et al. | 2024 | [2405.14867v2](https://arxiv.org/abs/2405.14867v2) | 26
**EC-DiT**. EC-DIT: Scaling Diffusion Transformers with Adaptive Expert-Choice Routing | Sun et al. | 2024 | [2410.02098v5](https://arxiv.org/abs/2410.02098v5) | 19
**FasterDiT**. FasterDiT: Towards Faster Diffusion Transformers Training without Architecture Modification | Yao et al. | 2024 | [2410.10356v2](https://arxiv.org/abs/2410.10356v2) | 17
**Flash Diffusion**. Flash Diffusion: Accelerating Any Conditional Diffusion Model for Few Steps Image Generation | Chadebec et al. | 2024 | [2406.02347v3](https://arxiv.org/abs/2406.02347v3) | 25
**Hunyuan-DiT**. Hunyuan-DiT: A Powerful Multi-Resolution Diffusion Transformer with Fine-Grained Chinese Understanding | Li et al. | 2024 | [2405.08748v1](https://arxiv.org/abs/2405.08748v1) | 25
**IntLoRA**. IntLoRA: Integral Low-rank Adaptation of Quantized Diffusion Models | Guo et al. | 2024 | [2410.21759v3](https://arxiv.org/abs/2410.21759v3) | 22
**LADD**. Fast High-Resolution Image Synthesis with Latent Adversarial Diffusion Distillation | Sauer et al. | 2024 | [2403.12015v1](https://arxiv.org/abs/2403.12015v1) | 19
**LAPTOP-Diff**. LAPTOP-Diff: Layer Pruning and Normalized Distillation for Compressing Diffusion Models | Zhang et al. | 2024 | [2404.11098v4](https://arxiv.org/abs/2404.11098v4) | 12
**MixDQ**. MixDQ: Memory-Efficient Few-Step Text-to-Image Diffusion Models with Metric-Decoupled Mixed Precision Quantization | Zhao et al. | 2024 | [2405.17873v2](https://arxiv.org/abs/2405.17873v2) | 29
**PixArt-Σ**. PixArt-Σ: Weak-to-Strong Training of Diffusion Transformer for 4K Text-to-Image Generation | Chen et al. | 2024 | [2403.04692v2](https://arxiv.org/abs/2403.04692v2) | 30
**PTQ4DiT**. PTQ4DiT: Post-training Quantization for Diffusion Transformers | Wu et al. | 2024 | [2405.16005v3](https://arxiv.org/abs/2405.16005v3) | 18
**Q-DiT**. Q-DiT: Accurate Post-Training Quantization for Diffusion Transformers | Chen et al. | 2024 | [2406.17343v2](https://arxiv.org/abs/2406.17343v2) | 10
**Quantized Diffusion Tuning**. Memory-Efficient Fine-Tuning for Quantized Diffusion Model | Ryu et al. | 2024 | [2401.04339v2](https://arxiv.org/abs/2401.04339v2) | 30
**REPA**. Representation Alignment for Generation: Training Diffusion Transformers Is Easier Than You Think | Yu et al. | 2024 | [2410.06940v4](https://arxiv.org/abs/2410.06940v4) | 43
**Sana**. SANA: Efficient High-Resolution Image Synthesis with Linear Diffusion Transformers | Xie et al. | 2024 | [2410.10629v3](https://arxiv.org/abs/2410.10629v3) | 23
**SaRA**. SaRA: High-Efficient Diffusion Model Fine-tuning with Progressive Sparse Low-Rank Adaptation | Hu et al. | 2024 | [2409.06633v2](https://arxiv.org/abs/2409.06633v2) | 30
**SCott**. SCott: Accelerating Diffusion Models with Stochastic Consistency Distillation | Liu et al. | 2024 | [2403.01505v4](https://arxiv.org/abs/2403.01505v4) | 23
**SD-DiT**. SD-DiT: Unleashing the Power of Self-supervised Discrimination in Diffusion Transformer | Zhu et al. | 2024 | [2403.17004v1](https://arxiv.org/abs/2403.17004v1) | 13
**SDXL Distillation**. Progressive Knowledge Distillation Of Stable Diffusion XL Using Layer Level Loss | Gupta et al. | 2024 | [2401.02677v1](https://arxiv.org/abs/2401.02677v1) | 9
**SDXL-Lightning**. SDXL-Lightning: Progressive Adversarial Diffusion Distillation | Lin et al. | 2024 | [2402.13929v3](https://arxiv.org/abs/2402.13929v3) | 13
**Shortcut Models**. One Step Diffusion via Shortcut Models | Frans et al. | 2024 | [2410.12557v3](https://arxiv.org/abs/2410.12557v3) | 17
**SiT**. SiT: Exploring Flow and Diffusion-based Generative Models with Scalable Interpolant Transformers | Ma et al. | 2024 | [2401.08740v2](https://arxiv.org/abs/2401.08740v2) | 35
**Stable Diffusion 3**. Scaling Rectified Flow Transformers for High-Resolution Image Synthesis | Esser et al. | 2024 | [2403.03206v1](https://arxiv.org/abs/2403.03206v1) | 28
**Δ-DiT**. Δ-DiT: A Training-Free Acceleration Method Tailored for Diffusion Transformers | Chen et al. | 2024 | [2406.01125v1](https://arxiv.org/abs/2406.01125v1) | 12
**AnimateDiff**. AnimateDiff: Animate Your Personalized Text-to-Image Diffusion Models without Specific Tuning | Guo et al. | 2023 | [2307.04725v2](https://arxiv.org/abs/2307.04725v2) | 13
**Consistency Models**. Consistency Models | Song et al. | 2023 | [2303.01469v2](https://arxiv.org/abs/2303.01469v2) | 42
**ControlNet**. Adding Conditional Control to Text-to-Image Diffusion Models | Zhang et al. | 2023 | [2302.05543v3](https://arxiv.org/abs/2302.05543v3) | 12
**DeepCache**. DeepCache: Accelerating Diffusion Models for Free | Ma et al. | 2023 | [2312.00858v2](https://arxiv.org/abs/2312.00858v2) | 18
**Diffusion DPO**. Diffusion Model Alignment Using Direct Preference Optimization | Wallace et al. | 2023 | [2311.12908v1](https://arxiv.org/abs/2311.12908v1) | 25
**DMD**. One-step Diffusion with Distribution Matching Distillation | Yin et al. | 2023 | [2311.18828v4](https://arxiv.org/abs/2311.18828v4) | 22
**EDM2**. Analyzing and Improving the Training Dynamics of Diffusion Models | Karras et al. | 2023 | [2312.02696v2](https://arxiv.org/abs/2312.02696v2) | 39
**FreeU**. FreeU: Free Lunch in Diffusion U-Net | Si et al. | 2023 | [2309.11497v2](https://arxiv.org/abs/2309.11497v2) | 12
**InstaFlow**. InstaFlow: One Step is Enough for High-Quality Diffusion-Based Text-to-Image Generation | Liu et al. | 2023 | [2309.06380v2](https://arxiv.org/abs/2309.06380v2) | 30
**IP-Adapter**. IP-Adapter: Text Compatible Image Prompt Adapter for Text-to-Image Diffusion Models | Ye et al. | 2023 | [2308.06721v1](https://arxiv.org/abs/2308.06721v1) | 16
**KOALA**. KOALA: Empirical Lessons Toward Memory-Efficient and Fast Diffusion Models for Text-to-Image Synthesis | Lee et al. | 2023 | [2312.04005v3](https://arxiv.org/abs/2312.04005v3) | 37
**LCM**. Latent Consistency Models: Synthesizing High-Resolution Images with Few-Step Inference | Luo et al. | 2023 | [2310.04378v1](https://arxiv.org/abs/2310.04378v1) | 18
**LCM-LoRA**. LCM-LoRA: A Universal Stable-Diffusion Acceleration Module | Luo et al. | 2023 | [2311.05556v1](https://arxiv.org/abs/2311.05556v1) | 7
**Min-SNR**. Efficient Diffusion Training via Min-SNR Weighting Strategy | Hang et al. | 2023 | [2303.09556v3](https://arxiv.org/abs/2303.09556v3) | 18
**Noise Schedules**. Common Diffusion Noise Schedules and Sample Steps are Flawed | Lin et al. | 2023 | [2305.08891v4](https://arxiv.org/abs/2305.08891v4) | 8
**PixArt-α**. PixArt-α: Fast Training of Diffusion Transformer for Photorealistic Text-to-Image Synthesis | Chen et al. | 2023 | [2310.00426v3](https://arxiv.org/abs/2310.00426v3) | 31
**SDXL**. SDXL: Improving Latent Diffusion Models for High-Resolution Image Synthesis | Podell et al. | 2023 | [2307.01952v1](https://arxiv.org/abs/2307.01952v1) | 21
**Stable Video Diffusion**. Stable Video Diffusion: Scaling Latent Video Diffusion Models to Large Datasets | Blattmann et al. | 2023 | [2311.15127v1](https://arxiv.org/abs/2311.15127v1) | 30
**SVDiff**. SVDiff: Compact Parameter Space for Diffusion Fine-Tuning | Han et al. | 2023 | [2303.11305v4](https://arxiv.org/abs/2303.11305v4) | 22
**UniPC**. UniPC: A Unified Predictor-Corrector Framework for Fast Sampling of Diffusion Models | Zhao et al. | 2023 | [2302.04867v4](https://arxiv.org/abs/2302.04867v4) | 28
**Classifier-Free Guidance**. Classifier-Free Diffusion Guidance | Ho & Salimans | 2022 | [2207.12598v1](https://arxiv.org/abs/2207.12598v1) | 14
**DALL·E 2**. Hierarchical Text-Conditional Image Generation with CLIP Latents | Ramesh et al. | 2022 | [2204.06125v1](https://arxiv.org/abs/2204.06125v1) | 27
**DEIS**. Fast Sampling of Diffusion Models with Exponential Integrator | Zhang & Chen | 2022 | [2204.13902v4](https://arxiv.org/abs/2204.13902v4) | 33
**DiT**. Scalable Diffusion Models with Transformers | Peebles & Xie | 2022 | [2212.09748v2](https://arxiv.org/abs/2212.09748v2) | 25
**DPM-Solver**. DPM-Solver: A Fast ODE Solver for Diffusion Probabilistic Model Sampling in Around 10 Steps | Lu et al. | 2022 | [2206.00927v3](https://arxiv.org/abs/2206.00927v3) | 31
**DPM-Solver++**. DPM-Solver++: Fast Solver for Guided Sampling of Diffusion Probabilistic Models | Lu et al. | 2022 | [2211.01095v3](https://arxiv.org/abs/2211.01095v3) | 24
**DreamBooth**. DreamBooth: Fine Tuning Text-to-Image Diffusion Models for Subject-Driven Generation | Ruiz et al. | 2022 | [2208.12242v2](https://arxiv.org/abs/2208.12242v2) | 25
**DreamFusion**. DreamFusion: Text-to-3D using 2D Diffusion | Poole et al. | 2022 | [2209.14988v1](https://arxiv.org/abs/2209.14988v1) | 18
**EDM**. Elucidating the Design Space of Diffusion-Based Generative Models | Karras et al. | 2022 | [2206.00364v2](https://arxiv.org/abs/2206.00364v2) | 47
**Flow Matching**. Flow Matching for Generative Modeling | Lipman et al. | 2022 | [2210.02747v2](https://arxiv.org/abs/2210.02747v2) | 28
**Imagen**. Photorealistic Text-to-Image Diffusion Models with Deep Language Understanding | Saharia et al. | 2022 | [2205.11487v1](https://arxiv.org/abs/2205.11487v1) | 46
**InstructPix2Pix**. InstructPix2Pix: Learning to Follow Image Editing Instructions | Brooks et al. | 2022 | [2211.09800v2](https://arxiv.org/abs/2211.09800v2) | 15
**Make-A-Video**. Make-A-Video: Text-to-Video Generation without Text-Video Data | Singer et al. | 2022 | [2209.14792v1](https://arxiv.org/abs/2209.14792v1) | 13
**Progressive Distillation**. Progressive Distillation for Fast Sampling of Diffusion Models | Salimans & Ho | 2022 | [2202.00512v2](https://arxiv.org/abs/2202.00512v2) | 21
**Prompt-to-Prompt**. Prompt-to-Prompt Image Editing with Cross Attention Control | Hertz et al. | 2022 | [2208.01626v1](https://arxiv.org/abs/2208.01626v1) | 19
**Rectified Flow**. Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow | Liu et al. | 2022 | [2209.03003v1](https://arxiv.org/abs/2209.03003v1) | 41
**Semantic Image Synthesis**. Semantic Image Synthesis via Diffusion Models | Zhou et al. | 2022 | [2207.00050v4](https://arxiv.org/abs/2207.00050v4) | 12
**Textual Inversion**. An Image is Worth One Word: Personalizing Text-to-Image Generation using Textual Inversion | Gal et al. | 2022 | [2208.01618v1](https://arxiv.org/abs/2208.01618v1) | 26
**Tune-A-Video**. Tune-A-Video: One-Shot Tuning of Image Diffusion Models for Text-to-Video Generation | Wu et al. | 2022 | [2212.11565v2](https://arxiv.org/abs/2212.11565v2) | 16
**Video Diffusion**. Video Diffusion Models | Ho et al. | 2022 | [2204.03458v2](https://arxiv.org/abs/2204.03458v2) | 15
**ADM**. Diffusion Models Beat GANs on Image Synthesis | Dhariwal & Nichol | 2021 | [2105.05233v4](https://arxiv.org/abs/2105.05233v4) | 44
**Cascaded Diffusion**. Cascaded Diffusion Models for High Fidelity Image Generation | Ho et al. | 2021 | [2106.15282v3](https://arxiv.org/abs/2106.15282v3) | 33
**GLIDE**. GLIDE: Towards Photorealistic Image Generation and Editing with Text-Guided Diffusion Models | Nichol et al. | 2021 | [2112.10741v3](https://arxiv.org/abs/2112.10741v3) | 20
**Improved DDPM**. Improved Denoising Diffusion Probabilistic Models | Nichol & Dhariwal | 2021 | [2102.09672v1](https://arxiv.org/abs/2102.09672v1) | 17
**LDM**. High-Resolution Image Synthesis with Latent Diffusion Models | Rombach et al. | 2021 | [2112.10752v2](https://arxiv.org/abs/2112.10752v2) | 45
**Palette**. Palette: Image-to-Image Diffusion Models | Saharia et al. | 2021 | [2111.05826v2](https://arxiv.org/abs/2111.05826v2) | 29
**SR3**. Image Super-Resolution via Iterative Refinement | Saharia et al. | 2021 | [2104.07636v2](https://arxiv.org/abs/2104.07636v2) | 28
**DDIM**. Denoising Diffusion Implicit Models | Song et al. | 2020 | [2010.02502v4](https://arxiv.org/abs/2010.02502v4) | 22
**DDPM**. Denoising Diffusion Probabilistic Models | Ho et al. | 2020 | [2006.11239v2](https://arxiv.org/abs/2006.11239v2) | 25
**Score SDE**. Score-Based Generative Modeling through Stochastic Differential Equations | Song et al. | 2020 | [2011.13456v2](https://arxiv.org/abs/2011.13456v2) | 36
**NCSN**. Generative Modeling by Estimating Gradients of the Data Distribution | Song & Ermon | 2019 | [1907.05600v3](https://arxiv.org/abs/1907.05600v3) | 23
**Diffusion Probabilistic Models**. Deep Unsupervised Learning using Nonequilibrium Thermodynamics | Sohl-Dickstein et al. | 2015 | [1503.03585v8](https://arxiv.org/abs/1503.03585v8) | 18

## Поиск и RAG

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**Adaptive Chunking**. Adaptive Chunking: Optimizing Chunking-Method Selection for RAG | Júnior et al. | 2026 | [2603.25333v1](https://arxiv.org/abs/2603.25333v1) | 17
**Adaptive Hybrid Retrieval**. Exact Adaptive Hybrid Retrieval Without Fixed Top-L Cutoffs | Zhang | 2026 | [2608.07152v1](https://arxiv.org/abs/2608.07152v1) | 10
**Fusion Tax**. The Fusion Tax: A Diagnostic Analysis of When Hybrid Retrieval Hurts | Chauhan & Agarwal | 2026 | [2610.30612v1](https://arxiv.org/abs/2610.30612v1) | 18
**Hybrid Long RAG**. Uncertainty-Aware Hybrid Retrieval for Long-Document RAG | Jung & Wang | 2026 | [2606.13550v1](https://arxiv.org/abs/2606.13550v1) | 16
**Hybrid Retrieval Budget**. Top-K Is Not a Budget for Hybrid Retrieval | Zhang | 2026 | [2609.15143v1](https://arxiv.org/abs/2609.15143v1) | 5
**Intent-Aware Retrieval**. Efficient RAG with Intent-Aware Retrieval and Semantics-Preserving Chunking | Puspitasari et al. | 2026 | [2606.01240v1](https://arxiv.org/abs/2606.01240v1) | 14
**Multi-Hop Filtering**. Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It | Kumar | 2026 | [2608.00585v1](https://arxiv.org/abs/2608.00585v1) | 9
**RAG Architectures**. Chunking, Retrieval, and Re-ranking: An Empirical Evaluation of RAG Architectures for Policy Document Question Answering | Maharjan & Yadav | 2026 | [2601.15457v1](https://arxiv.org/abs/2601.15457v1) | 5
**Retriever Evaluation**. A Systematic Multi-Domain Evaluation of Document Retrievers | Velev & Spitz | 2026 | [2609.29455v1](https://arxiv.org/abs/2609.29455v1) | 21
**Retriever vs Chunk Context**. Upgrade the Retriever First: What an LLM Call per Chunk Buys in RAG | Mangla | 2026 | [2603.23533v4](https://arxiv.org/abs/2603.23533v4) | 29
**SciRet**. SciRet: A Compute-Aware Empirical Study of Retrieval and Reranking for Scientific RAG | Apurba et al. | 2026 | [2608.03860v1](https://arxiv.org/abs/2608.03860v1) | 6
**Structured RAG**. SRAG: RAG with Structured Data Improves Vector Retrieval | Shah et al. | 2026 | [2603.26670v1](https://arxiv.org/abs/2603.26670v1) | 9
**DAT**. DAT: Dynamic Alpha Tuning for Hybrid Retrieval in Retrieval-Augmented Generation | Hsu et al. | 2025 | [2503.23013v2](https://arxiv.org/abs/2503.23013v2) | 18
**LiveRAG**. Evaluating Hybrid Retrieval Augmented Generation using Dynamic Test Sets: LiveRAG Challenge | Fensore et al. | 2025 | [2506.22644v1](https://arxiv.org/abs/2506.22644v1) | 4
**Qwen3 Embedding**. Qwen3 Embedding: Advancing Text Embedding and Reranking Through Foundation Models | Zhang et al. | 2025 | [2506.05176v3](https://arxiv.org/abs/2506.05176v3) | 14
**SAGE**. SAGE: A Framework of Precise Retrieval for RAG | Zhang et al. | 2025 | [2503.01713v3](https://arxiv.org/abs/2503.01713v3) | 14
**SmartChunk**. SmartChunk Retrieval: Query-Aware Chunk Compression with Planning for Efficient Document RAG | Zhang et al. | 2025 | [2602.22225v1](https://arxiv.org/abs/2602.22225v1) | 26
**Adaptive-RAG**. Adaptive-RAG: Learning to Adapt Retrieval-Augmented Large Language Models through Question Complexity | Jeong et al. | 2024 | [2403.14403v2](https://arxiv.org/abs/2403.14403v2) | 15
**BGE-M3**. M3-Embedding: Multi-Linguality, Multi-Functionality, Multi-Granularity Text Embeddings Through Self-Knowledge Distillation | Chen et al. | 2024 | [2402.03216v5](https://arxiv.org/abs/2402.03216v5) | 18
**Blended RAG**. Blended RAG: Improving RAG (Retriever-Augmented Generation) Accuracy with Semantic Search and Hybrid Query-Based Retrievers | Sawarkar et al. | 2024 | [2404.07220v2](https://arxiv.org/abs/2404.07220v2) | 7
**ChunkRAG**. ChunkRAG: Novel LLM-Chunk Filtering Method for RAG Systems | Singh et al. | 2024 | [2410.19572v5](https://arxiv.org/abs/2410.19572v5) | 10
**CRAG**. Corrective Retrieval Augmented Generation | Yan et al. | 2024 | [2401.15884v3](https://arxiv.org/abs/2401.15884v3) | 16
**CRAG Benchmark**. CRAG -- Comprehensive RAG Benchmark | Yang et al. | 2024 | [2406.04744v2](https://arxiv.org/abs/2406.04744v2) | 20
**DR-RAG**. DR-RAG: Applying Dynamic Document Relevance to Retrieval-Augmented Generation for Question-Answering | Hei et al. | 2024 | [2406.07348v3](https://arxiv.org/abs/2406.07348v3) | 17
**GraphRAG**. From Local to Global: A Graph RAG Approach to Query-Focused Summarization | Edge et al. | 2024 | [2404.16130v2](https://arxiv.org/abs/2404.16130v2) | 26
**HyPA-RAG**. HyPA-RAG: A Hybrid Parameter Adaptive Retrieval-Augmented Generation System for AI Legal and Policy Applications | Kalra et al. | 2024 | [2409.09046v2](https://arxiv.org/abs/2409.09046v2) | 19
**Late Chunking**. Late Chunking: Contextual Chunk Embeddings Using Long-Context Embedding Models | Günther et al. | 2024 | [2409.04701v3](https://arxiv.org/abs/2409.04701v3) | 14
**Multilingual E5**. Multilingual E5 Text Embeddings: A Technical Report | Wang et al. | 2024 | [2402.05672v1](https://arxiv.org/abs/2402.05672v1) | 6
**RAFT**. RAFT: Adapting Language Model to Domain Specific RAG | Zhang et al. | 2024 | [2403.10131v2](https://arxiv.org/abs/2403.10131v2) | 12
**RAG Best Practices**. Searching for Best Practices in Retrieval-Augmented Generation | Wang et al. | 2024 | [2407.01219v1](https://arxiv.org/abs/2407.01219v1) | 22
**RAG Evaluation**. Evaluation of Retrieval-Augmented Generation: A Survey | Yu et al. | 2024 | [2405.07437v2](https://arxiv.org/abs/2405.07437v2) | 21
**RAG for LLMs**. A Survey on Retrieval-Augmented Text Generation for Large Language Models | Huang & Huang | 2024 | [2404.10981v2](https://arxiv.org/abs/2404.10981v2) | 37
**RAG vs Long Context**. Retrieval Augmented Generation or Long-Context LLMs? A Comprehensive Study and Hybrid Approach | Li et al. | 2024 | [2407.16833v2](https://arxiv.org/abs/2407.16833v2) | 13
**RAG-Fusion**. RAG-Fusion: a New Take on Retrieval-Augmented Generation | Rackauckas | 2024 | [2402.03367v2](https://arxiv.org/abs/2402.03367v2) | 8
**RAGChecker**. RAGChecker: A Fine-grained Framework for Diagnosing Retrieval-Augmented Generation | Ru et al. | 2024 | [2408.08067v2](https://arxiv.org/abs/2408.08067v2) | 27
**RAPTOR**. RAPTOR: Recursive Abstractive Processing for Tree-Organized Retrieval | Sarthi et al. | 2024 | [2401.18059v1](https://arxiv.org/abs/2401.18059v1) | 23
**Robust RAG**. Certifiably Robust RAG against Retrieval Corruption | Xiang et al. | 2024 | [2405.15556v2](https://arxiv.org/abs/2405.15556v2) | 19
**Scientific Hybrid Retrieval**. Sparse Meets Dense: A Hybrid Approach to Enhance Scientific Document Retrieval | Mandikal & Mooney | 2024 | [2401.04055v1](https://arxiv.org/abs/2401.04055v1) | 8
**ALCE**. Enabling Large Language Models to Generate Text with Citations | Gao et al. | 2023 | [2305.14627v2](https://arxiv.org/abs/2305.14627v2) | 24
**BGE**. C-Pack: Packed Resources For General Chinese Embeddings | Xiao et al. | 2023 | [2309.07597v5](https://arxiv.org/abs/2309.07597v5) | 9
**Dense X Retrieval**. Dense X Retrieval: What Retrieval Granularity Should We Use? | Chen et al. | 2023 | [2312.06648v3](https://arxiv.org/abs/2312.06648v3) | 19
**E5-Mistral**. Improving Text Embeddings with Large Language Models | Wang et al. | 2023 | [2401.00368v3](https://arxiv.org/abs/2401.00368v3) | 20
**FLARE**. Active Retrieval Augmented Generation | Jiang et al. | 2023 | [2305.06983v2](https://arxiv.org/abs/2305.06983v2) | 24
**Lost in the Middle**. Lost in the Middle: How Language Models Use Long Contexts | Liu et al. | 2023 | [2307.03172v3](https://arxiv.org/abs/2307.03172v3) | 18
**Query Rewrite**. Query Rewriting for Retrieval-Augmented Large Language Models | Ma et al. | 2023 | [2305.14283v3](https://arxiv.org/abs/2305.14283v3) | 13
**Query2doc**. Query2doc: Query Expansion with Large Language Models | Wang et al. | 2023 | [2303.07678v2](https://arxiv.org/abs/2303.07678v2) | 10
**RAG Survey**. Retrieval-Augmented Generation for Large Language Models: A Survey | Gao et al. | 2023 | [2312.10997v5](https://arxiv.org/abs/2312.10997v5) | 21
**RAGAS**. Ragas: Automated Evaluation of Retrieval Augmented Generation | Es et al. | 2023 | [2309.15217v2](https://arxiv.org/abs/2309.15217v2) | 8
**REPLUG**. REPLUG: Retrieval-Augmented Black-Box Language Models | Shi et al. | 2023 | [2301.12652v4](https://arxiv.org/abs/2301.12652v4) | 12
**Self-RAG**. Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection | Asai et al. | 2023 | [2310.11511v1](https://arxiv.org/abs/2310.11511v1) | 30
**Atlas**. Atlas: Few-shot Learning with Retrieval Augmented Language Models | Izacard et al. | 2022 | [2208.03299v3](https://arxiv.org/abs/2208.03299v3) | 33
**E5**. Text Embeddings by Weakly-Supervised Contrastive Pre-training | Wang et al. | 2022 | [2212.03533v2](https://arxiv.org/abs/2212.03533v2) | 17
**HyDE**. Precise Zero-Shot Dense Retrieval without Relevance Labels | Gao et al. | 2022 | [2212.10496v1](https://arxiv.org/abs/2212.10496v1) | 11
**InPars**. InPars: Data Augmentation for Information Retrieval using Large Language Models | Bonifacio et al. | 2022 | [2202.05144v1](https://arxiv.org/abs/2202.05144v1) | 15
**IRCoT**. Interleaving Retrieval with Chain-of-Thought Reasoning for Knowledge-Intensive Multi-Step Questions | Trivedi et al. | 2022 | [2212.10509v2](https://arxiv.org/abs/2212.10509v2) | 22
**Light Hybrid Retrievers**. A Study on the Efficiency and Generalization of Light Hybrid Retrievers | Luo et al. | 2022 | [2210.01371v2](https://arxiv.org/abs/2210.01371v2) | 8
**MTEB**. MTEB: Massive Text Embedding Benchmark | Muennighoff et al. | 2022 | [2210.07316v3](https://arxiv.org/abs/2210.07316v3) | 24
**BEIR**. BEIR: A Heterogenous Benchmark for Zero-shot Evaluation of Information Retrieval Models | Thakur et al. | 2021 | [2104.08663v4](https://arxiv.org/abs/2104.08663v4) | 24
**ColBERTv2**. ColBERTv2: Effective and Efficient Retrieval via Lightweight Late Interaction | Santhanam et al. | 2021 | [2112.01488v3](https://arxiv.org/abs/2112.01488v3) | 20
**Contriever**. Unsupervised Dense Information Retrieval with Contrastive Learning | Izacard et al. | 2021 | [2112.09118v4](https://arxiv.org/abs/2112.09118v4) | 21
**RETRO**. Improving language models by retrieving from trillions of tokens | Borgeaud et al. | 2021 | [2112.04426v3](https://arxiv.org/abs/2112.04426v3) | 43
**SimCSE**. SimCSE: Simple Contrastive Learning of Sentence Embeddings | Gao et al. | 2021 | [2104.08821v4](https://arxiv.org/abs/2104.08821v4) | 17
**SPLADE**. SPLADE: Sparse Lexical and Expansion Model for First Stage Ranking | Formal et al. | 2021 | [2107.05720v1](https://arxiv.org/abs/2107.05720v1) | 5
**SPLADE v2**. SPLADE v2: Sparse Lexical and Expansion Model for Information Retrieval | Formal et al. | 2021 | [2109.10086v1](https://arxiv.org/abs/2109.10086v1) | 6
**ANCE**. Approximate Nearest Neighbor Negative Contrastive Learning for Dense Text Retrieval | Xiong et al. | 2020 | [2007.00808v2](https://arxiv.org/abs/2007.00808v2) | 16
**ColBERT**. ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT | Khattab & Zaharia | 2020 | [2004.12832v2](https://arxiv.org/abs/2004.12832v2) | 10
**DPR**. Dense Passage Retrieval for Open-Domain Question Answering | Karpukhin et al. | 2020 | [2004.04906v3](https://arxiv.org/abs/2004.04906v3) | 13
**FiD**. Leveraging Passage Retrieval with Generative Models for Open Domain Question Answering | Izacard & Grave | 2020 | [2007.01282v2](https://arxiv.org/abs/2007.01282v2) | 6
**RAG**. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks | Lewis et al. | 2020 | [2005.11401v4](https://arxiv.org/abs/2005.11401v4) | 19
**REALM**. REALM: Retrieval-Augmented Language Model Pre-Training | Guu et al. | 2020 | [2002.08909v1](https://arxiv.org/abs/2002.08909v1) | 12
**BERT Reranker**. Passage Re-ranking with BERT | Nogueira & Cho | 2019 | [1901.04085v5](https://arxiv.org/abs/1901.04085v5) | 5
**ORQA**. Latent Retrieval for Weakly Supervised Open Domain Question Answering | Lee et al. | 2019 | [1906.00300v3](https://arxiv.org/abs/1906.00300v3) | 11
**Sentence-BERT**. Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks | Reimers & Gurevych | 2019 | [1908.10084v1](https://arxiv.org/abs/1908.10084v1) | 11
**SQuAD**. SQuAD: 100,000+ Questions for Machine Comprehension of Text | Rajpurkar et al. | 2016 | [1606.05250v3](https://arxiv.org/abs/1606.05250v3) | 10

## Языковые модели

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**DeepSeek-R1**. DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning | DeepSeek-AI et al. | 2025 | [2501.12948v2](https://arxiv.org/abs/2501.12948v2) | 86
**Gemma 3**. Gemma 3 Technical Report | Team et al. | 2025 | [2503.19786v1](https://arxiv.org/abs/2503.19786v1) | 25
**Qwen3**. Qwen3 Technical Report | Yang et al. | 2025 | [2505.09388v1](https://arxiv.org/abs/2505.09388v1) | 35
**DeepSeek-V2**. DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model | DeepSeek-AI et al. | 2024 | [2405.04434v5](https://arxiv.org/abs/2405.04434v5) | 52
**DeepSeek-V3**. DeepSeek-V3 Technical Report | DeepSeek-AI et al. | 2024 | [2412.19437v2](https://arxiv.org/abs/2412.19437v2) | 53
**Gemini 1.5**. Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context | Team et al. | 2024 | [2403.05530v5](https://arxiv.org/abs/2403.05530v5) | 154
**Gemma 2**. Gemma 2: Improving Open Language Models at a Practical Size | Team et al. | 2024 | [2408.00118v3](https://arxiv.org/abs/2408.00118v3) | 21
**Llama 3**. The Llama 3 Herd of Models | Grattafiori et al. | 2024 | [2407.21783v3](https://arxiv.org/abs/2407.21783v3) | 92
**LongRoPE**. LongRoPE: Extending LLM Context Window Beyond 2 Million Tokens | Ding et al. | 2024 | [2402.13753v1](https://arxiv.org/abs/2402.13753v1) | 13
**Mamba-2**. Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality | Dao & Gu | 2024 | [2405.21060v1](https://arxiv.org/abs/2405.21060v1) | 52
**Mixtral**. Mixtral of Experts | Jiang et al. | 2024 | [2401.04088v1](https://arxiv.org/abs/2401.04088v1) | 13
**OLMo**. OLMo: Accelerating the Science of Language Models | Groeneveld et al. | 2024 | [2402.00838v4](https://arxiv.org/abs/2402.00838v4) | 21
**Phi-3**. Phi-3 Technical Report: A Highly Capable Language Model Locally on Your Phone | Abdin et al. | 2024 | [2404.14219v4](https://arxiv.org/abs/2404.14219v4) | 24
**Qwen2.5**. Qwen2.5 Technical Report | Qwen et al. | 2024 | [2412.15115v2](https://arxiv.org/abs/2412.15115v2) | 26
**StarCoder2**. StarCoder 2 and The Stack v2: The Next Generation | Lozhkov et al. | 2024 | [2402.19173v1](https://arxiv.org/abs/2402.19173v1) | 61
**Code Llama**. Code Llama: Open Foundation Models for Code | Rozière et al. | 2023 | [2308.12950v3](https://arxiv.org/abs/2308.12950v3) | 48
**Hyena**. Hyena Hierarchy: Towards Larger Convolutional Language Models | Poli et al. | 2023 | [2302.10866v3](https://arxiv.org/abs/2302.10866v3) | 38
**LLaMA**. LLaMA: Open and Efficient Foundation Language Models | Touvron et al. | 2023 | [2302.13971v1](https://arxiv.org/abs/2302.13971v1) | 27
**Llama 2**. Llama 2: Open Foundation and Fine-Tuned Chat Models | Touvron et al. | 2023 | [2307.09288v2](https://arxiv.org/abs/2307.09288v2) | 77
**Mamba**. Mamba: Linear-Time Sequence Modeling with Selective State Spaces | Gu & Dao | 2023 | [2312.00752v2](https://arxiv.org/abs/2312.00752v2) | 36
**Mistral 7B**. Mistral 7B | Jiang et al. | 2023 | [2310.06825v1](https://arxiv.org/abs/2310.06825v1) | 9
**Phi-1.5**. Textbooks Are All You Need II: phi-1.5 technical report | Li et al. | 2023 | [2309.05463v1](https://arxiv.org/abs/2309.05463v1) | 16
**Position Interpolation**. Extending Context Window of Large Language Models via Positional Interpolation | Chen et al. | 2023 | [2306.15595v2](https://arxiv.org/abs/2306.15595v2) | 18
**Qwen**. Qwen Technical Report | Bai et al. | 2023 | [2309.16609v1](https://arxiv.org/abs/2309.16609v1) | 59
**RetNet**. Retentive Network: A Successor to Transformer for Large Language Models | Sun et al. | 2023 | [2307.08621v4](https://arxiv.org/abs/2307.08621v4) | 14
**RWKV**. RWKV: Reinventing RNNs for the Transformer Era | Peng et al. | 2023 | [2305.13048v2](https://arxiv.org/abs/2305.13048v2) | 30
**StarCoder**. StarCoder: may the source be with you! | Li et al. | 2023 | [2305.06161v2](https://arxiv.org/abs/2305.06161v2) | 55
**YaRN**. YaRN: Efficient Context Window Extension of Large Language Models | Peng et al. | 2023 | [2309.00071v3](https://arxiv.org/abs/2309.00071v3) | 20
**BLOOM**. BLOOM: A 176B-Parameter Open-Access Multilingual Language Model | Workshop et al. | 2022 | [2211.05100v4](https://arxiv.org/abs/2211.05100v4) | 73
**Chinchilla**. Training Compute-Optimal Large Language Models | Hoffmann et al. | 2022 | [2203.15556v1](https://arxiv.org/abs/2203.15556v1) | 36
**GIT**. GIT: A Generative Image-to-text Transformer for Vision and Language | Wang et al. | 2022 | [2205.14100v5](https://arxiv.org/abs/2205.14100v5) | 49
**OPT**. OPT: Open Pre-trained Transformer Language Models | Zhang et al. | 2022 | [2205.01068v4](https://arxiv.org/abs/2205.01068v4) | 30
**PaLM**. PaLM: Scaling Language Modeling with Pathways | Chowdhery et al. | 2022 | [2204.02311v5](https://arxiv.org/abs/2204.02311v5) | 87
**ALiBi**. Train Short, Test Long: Attention with Linear Biases Enables Input Length Extrapolation | Press et al. | 2021 | [2108.12409v2](https://arxiv.org/abs/2108.12409v2) | 25
**Codex**. Evaluating Large Language Models Trained on Code | Chen et al. | 2021 | [2107.03374v2](https://arxiv.org/abs/2107.03374v2) | 35
**S4**. Efficiently Modeling Long Sequences with Structured State Spaces | Gu et al. | 2021 | [2111.00396v3](https://arxiv.org/abs/2111.00396v3) | 32
**Switch Transformers**. Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity | Fedus et al. | 2021 | [2101.03961v3](https://arxiv.org/abs/2101.03961v3) | 40
**V-MoE**. Scaling Vision with Sparse Mixture of Experts | Riquelme et al. | 2021 | [2106.05974v1](https://arxiv.org/abs/2106.05974v1) | 43
**Big Bird**. Big Bird: Transformers for Longer Sequences | Zaheer et al. | 2020 | [2007.14062v2](https://arxiv.org/abs/2007.14062v2) | 42
**DeBERTa**. DeBERTa: Decoding-enhanced BERT with Disentangled Attention | He et al. | 2020 | [2006.03654v6](https://arxiv.org/abs/2006.03654v6) | 23
**ELECTRA**. ELECTRA: Pre-training Text Encoders as Discriminators Rather Than Generators | Clark et al. | 2020 | [2003.10555v1](https://arxiv.org/abs/2003.10555v1) | 18
**GPT-3**. Language Models are Few-Shot Learners | Brown et al. | 2020 | [2005.14165v4](https://arxiv.org/abs/2005.14165v4) | 75
**GShard**. GShard: Scaling Giant Models with Conditional Computation and Automatic Sharding | Lepikhin et al. | 2020 | [2006.16668v1](https://arxiv.org/abs/2006.16668v1) | 35
**Linformer**. Linformer: Self-Attention with Linear Complexity | Wang et al. | 2020 | [2006.04768v3](https://arxiv.org/abs/2006.04768v3) | 12
**Longformer**. Longformer: The Long-Document Transformer | Beltagy et al. | 2020 | [2004.05150v2](https://arxiv.org/abs/2004.05150v2) | 17
**Performer**. Rethinking Attention with Performers | Choromanski et al. | 2020 | [2009.14794v4](https://arxiv.org/abs/2009.14794v4) | 38
**Reformer**. Reformer: The Efficient Transformer | Kitaev et al. | 2020 | [2001.04451v2](https://arxiv.org/abs/2001.04451v2) | 12
**Scaling Laws**. Scaling Laws for Neural Language Models | Kaplan et al. | 2020 | [2001.08361v1](https://arxiv.org/abs/2001.08361v1) | 30
**ALBERT**. ALBERT: A Lite BERT for Self-supervised Learning of Language Representations | Lan et al. | 2019 | [1909.11942v6](https://arxiv.org/abs/1909.11942v6) | 17
**BART**. BART: Denoising Sequence-to-Sequence Pre-training for Natural Language Generation, Translation, and Comprehension | Lewis et al. | 2019 | [1910.13461v1](https://arxiv.org/abs/1910.13461v1) | 10
**DistilBERT**. DistilBERT, a distilled version of BERT: smaller, faster, cheaper and lighter | Sanh et al. | 2019 | [1910.01108v4](https://arxiv.org/abs/1910.01108v4) | 5
**Multi-Query Attention**. Fast Transformer Decoding: One Write-Head is All You Need | Shazeer | 2019 | [1911.02150v1](https://arxiv.org/abs/1911.02150v1) | 9
**RoBERTa**. RoBERTa: A Robustly Optimized BERT Pretraining Approach | Liu et al. | 2019 | [1907.11692v1](https://arxiv.org/abs/1907.11692v1) | 13
**Sparse Transformer**. Generating Long Sequences with Sparse Transformers | Child et al. | 2019 | [1904.10509v1](https://arxiv.org/abs/1904.10509v1) | 10
**T5**. Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer | Raffel et al. | 2019 | [1910.10683v4](https://arxiv.org/abs/1910.10683v4) | 67
**Transformer-XL**. Transformer-XL: Attentive Language Models Beyond a Fixed-Length Context | Dai et al. | 2019 | [1901.02860v3](https://arxiv.org/abs/1901.02860v3) | 20
**XLNet**. XLNet: Generalized Autoregressive Pretraining for Language Understanding | Yang et al. | 2019 | [1906.08237v2](https://arxiv.org/abs/1906.08237v2) | 18
**BERT**. BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding | Devlin et al. | 2018 | [1810.04805v2](https://arxiv.org/abs/1810.04805v2) | 16
**ELMo**. Deep contextualized word representations | Peters et al. | 2018 | [1802.05365v2](https://arxiv.org/abs/1802.05365v2) | 15
**ULMFiT**. Universal Language Model Fine-tuning for Text Classification | Howard & Ruder | 2018 | [1801.06146v5](https://arxiv.org/abs/1801.06146v5) | 12
**ConvS2S**. Convolutional Sequence to Sequence Learning | Gehring et al. | 2017 | [1705.03122v3](https://arxiv.org/abs/1705.03122v3) | 15
**Sparsely-Gated MoE**. Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer | Shazeer et al. | 2017 | [1701.06538v1](https://arxiv.org/abs/1701.06538v1) | 19
**Transformer**. Attention Is All You Need | Vaswani et al. | 2017 | [1706.03762v7](https://arxiv.org/abs/1706.03762v7) | 15
**LayerNorm**. Layer Normalization | Ba et al. | 2016 | [1607.06450v1](https://arxiv.org/abs/1607.06450v1) | 14
**Back-Translation**. Improving Neural Machine Translation Models with Monolingual Data | Sennrich et al. | 2015 | [1511.06709v4](https://arxiv.org/abs/1511.06709v4) | 11
**Luong Attention**. Effective Approaches to Attention-based Neural Machine Translation | Luong et al. | 2015 | [1508.04025v5](https://arxiv.org/abs/1508.04025v5) | 11
**Neural Machine Translation**. Neural Machine Translation by Jointly Learning to Align and Translate | Bahdanau et al. | 2014 | [1409.0473v7](https://arxiv.org/abs/1409.0473v7) | 15
**Seq2Seq**. Sequence to Sequence Learning with Neural Networks | Sutskever et al. | 2014 | [1409.3215v3](https://arxiv.org/abs/1409.3215v3) | 9
**Negative Sampling**. Distributed Representations of Words and Phrases and their Compositionality | Mikolov et al. | 2013 | [1310.4546v1](https://arxiv.org/abs/1310.4546v1) | 9
**Word2Vec**. Efficient Estimation of Word Representations in Vector Space | Mikolov et al. | 2013 | [1301.3781v3](https://arxiv.org/abs/1301.3781v3) | 12

## Компьютерное зрение

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**SAM 2**. SAM 2: Segment Anything in Images and Videos | Ravi et al. | 2024 | [2408.00714v2](https://arxiv.org/abs/2408.00714v2) | 42
**YOLOv10**. YOLOv10: Real-Time End-to-End Object Detection | Wang et al. | 2024 | [2405.14458v2](https://arxiv.org/abs/2405.14458v2) | 21
**YOLOv9**. YOLOv9: Learning What You Want to Learn Using Programmable Gradient Information | Wang et al. | 2024 | [2402.13616v2](https://arxiv.org/abs/2402.13616v2) | 18
**3D Gaussian Splatting**. 3D Gaussian Splatting for Real-Time Radiance Field Rendering | Kerbl et al. | 2023 | [2308.04079v1](https://arxiv.org/abs/2308.04079v1) | 14
**ConvNeXt V2**. ConvNeXt V2: Co-designing and Scaling ConvNets with Masked Autoencoders | Woo et al. | 2023 | [2301.00808v1](https://arxiv.org/abs/2301.00808v1) | 15
**DINOv2**. DINOv2: Learning Robust Visual Features without Supervision | Oquab et al. | 2023 | [2304.07193v2](https://arxiv.org/abs/2304.07193v2) | 32
**Segment Anything**. Segment Anything | Kirillov et al. | 2023 | [2304.02643v1](https://arxiv.org/abs/2304.02643v1) | 30
**ConvNeXt**. A ConvNet for the 2020s | Liu et al. | 2022 | [2201.03545v2](https://arxiv.org/abs/2201.03545v2) | 15
**DINO Detector**. DINO: DETR with Improved DeNoising Anchor Boxes for End-to-End Object Detection | Zhang et al. | 2022 | [2203.03605v4](https://arxiv.org/abs/2203.03605v4) | 23
**Barlow Twins**. Barlow Twins: Self-Supervised Learning via Redundancy Reduction | Zbontar et al. | 2021 | [2103.03230v3](https://arxiv.org/abs/2103.03230v3) | 13
**DINO**. Emerging Properties in Self-Supervised Vision Transformers | Caron et al. | 2021 | [2104.14294v2](https://arxiv.org/abs/2104.14294v2) | 21
**EfficientNetV2**. EfficientNetV2: Smaller Models and Faster Training | Tan & Le | 2021 | [2104.00298v3](https://arxiv.org/abs/2104.00298v3) | 11
**MAE**. Masked Autoencoders Are Scalable Vision Learners | He et al. | 2021 | [2111.06377v3](https://arxiv.org/abs/2111.06377v3) | 14
**MLP-Mixer**. MLP-Mixer: An all-MLP Architecture for Vision | Tolstikhin et al. | 2021 | [2105.01601v4](https://arxiv.org/abs/2105.01601v4) | 16
**SegFormer**. SegFormer: Simple and Efficient Design for Semantic Segmentation with Transformers | Xie et al. | 2021 | [2105.15203v3](https://arxiv.org/abs/2105.15203v3) | 18
**Swin Transformer**. Swin Transformer: Hierarchical Vision Transformer using Shifted Windows | Liu et al. | 2021 | [2103.14030v2](https://arxiv.org/abs/2103.14030v2) | 14
**Swin Transformer V2**. Swin Transformer V2: Scaling Up Capacity and Resolution | Liu et al. | 2021 | [2111.09883v2](https://arxiv.org/abs/2111.09883v2) | 15
**VICReg**. VICReg: Variance-Invariance-Covariance Regularization for Self-Supervised Learning | Bardes et al. | 2021 | [2105.04906v3](https://arxiv.org/abs/2105.04906v3) | 23
**BYOL**. Bootstrap your own latent: A new approach to self-supervised Learning | Grill et al. | 2020 | [2006.07733v3](https://arxiv.org/abs/2006.07733v3) | 35
**Deformable DETR**. Deformable DETR: Deformable Transformers for End-to-End Object Detection | Zhu et al. | 2020 | [2010.04159v4](https://arxiv.org/abs/2010.04159v4) | 16
**DeiT**. Training data-efficient image transformers & distillation through attention | Touvron et al. | 2020 | [2012.12877v2](https://arxiv.org/abs/2012.12877v2) | 22
**DETR**. End-to-End Object Detection with Transformers | Carion et al. | 2020 | [2005.12872v3](https://arxiv.org/abs/2005.12872v3) | 26
**NeRF**. NeRF: Representing Scenes as Neural Radiance Fields for View Synthesis | Mildenhall et al. | 2020 | [2003.08934v2](https://arxiv.org/abs/2003.08934v2) | 25
**SimCLR**. A Simple Framework for Contrastive Learning of Visual Representations | Chen et al. | 2020 | [2002.05709v3](https://arxiv.org/abs/2002.05709v3) | 20
**ViT**. An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale | Dosovitskiy et al. | 2020 | [2010.11929v2](https://arxiv.org/abs/2010.11929v2) | 22
**YOLOv4**. YOLOv4: Optimal Speed and Accuracy of Object Detection | Bochkovskiy et al. | 2020 | [2004.10934v1](https://arxiv.org/abs/2004.10934v1) | 17
**AugMix**. AugMix: A Simple Data Processing Method to Improve Robustness and Uncertainty | Hendrycks et al. | 2019 | [1912.02781v2](https://arxiv.org/abs/1912.02781v2) | 15
**CutMix**. CutMix: Regularization Strategy to Train Strong Classifiers with Localizable Features | Yun et al. | 2019 | [1905.04899v2](https://arxiv.org/abs/1905.04899v2) | 14
**EfficientNet**. EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks | Tan & Le | 2019 | [1905.11946v5](https://arxiv.org/abs/1905.11946v5) | 11
**MixConv**. MixConv: Mixed Depthwise Convolutional Kernels | Tan & Le | 2019 | [1907.09595v3](https://arxiv.org/abs/1907.09595v3) | 13
**MobileNetV3**. Searching for MobileNetV3 | Howard et al. | 2019 | [1905.02244v5](https://arxiv.org/abs/1905.02244v5) | 11
**MoCo**. Momentum Contrast for Unsupervised Visual Representation Learning | He et al. | 2019 | [1911.05722v3](https://arxiv.org/abs/1911.05722v3) | 12
**RandAugment**. RandAugment: Practical automated data augmentation with a reduced search space | Cubuk et al. | 2019 | [1909.13719v2](https://arxiv.org/abs/1909.13719v2) | 13
**AutoAugment**. AutoAugment: Learning Augmentation Policies from Data | Cubuk et al. | 2018 | [1805.09501v3](https://arxiv.org/abs/1805.09501v3) | 14
**CBAM**. CBAM: Convolutional Block Attention Module | Woo et al. | 2018 | [1807.06521v2](https://arxiv.org/abs/1807.06521v2) | 17
**DeepLabv3+**. Encoder-Decoder with Atrous Separable Convolution for Semantic Image Segmentation | Chen et al. | 2018 | [1802.02611v3](https://arxiv.org/abs/1802.02611v3) | 18
**MobileNetV2**. MobileNetV2: Inverted Residuals and Linear Bottlenecks | Sandler et al. | 2018 | [1801.04381v4](https://arxiv.org/abs/1801.04381v4) | 14
**YOLOv3**. YOLOv3: An Incremental Improvement | Redmon & Farhadi | 2018 | [1804.02767v1](https://arxiv.org/abs/1804.02767v1) | 6
**DeepLabv3**. Rethinking Atrous Convolution for Semantic Image Segmentation | Chen et al. | 2017 | [1706.05587v3](https://arxiv.org/abs/1706.05587v3) | 14
**Focal Loss**. Focal Loss for Dense Object Detection | Lin et al. | 2017 | [1708.02002v2](https://arxiv.org/abs/1708.02002v2) | 10
**Mask R-CNN**. Mask R-CNN | He et al. | 2017 | [1703.06870v3](https://arxiv.org/abs/1703.06870v3) | 12
**Mixup**. mixup: Beyond Empirical Risk Minimization | Zhang et al. | 2017 | [1710.09412v2](https://arxiv.org/abs/1710.09412v2) | 13
**MobileNet**. MobileNets: Efficient Convolutional Neural Networks for Mobile Vision Applications | Howard et al. | 2017 | [1704.04861v1](https://arxiv.org/abs/1704.04861v1) | 9
**Non-local Networks**. Non-local Neural Networks | Wang et al. | 2017 | [1711.07971v3](https://arxiv.org/abs/1711.07971v3) | 10
**SE-Net**. Squeeze-and-Excitation Networks | Hu et al. | 2017 | [1709.01507v4](https://arxiv.org/abs/1709.01507v4) | 13
**DenseNet**. Densely Connected Convolutional Networks | Huang et al. | 2016 | [1608.06993v5](https://arxiv.org/abs/1608.06993v5) | 9
**FPN**. Feature Pyramid Networks for Object Detection | Lin et al. | 2016 | [1612.03144v2](https://arxiv.org/abs/1612.03144v2) | 10
**Inception-ResNet**. Inception-v4, Inception-ResNet and the Impact of Residual Connections on Learning | Szegedy et al. | 2016 | [1602.07261v2](https://arxiv.org/abs/1602.07261v2) | 12
**PointNet**. PointNet: Deep Learning on Point Sets for 3D Classification and Segmentation | Qi et al. | 2016 | [1612.00593v2](https://arxiv.org/abs/1612.00593v2) | 19
**ResNet v2**. Identity Mappings in Deep Residual Networks | He et al. | 2016 | [1603.05027v3](https://arxiv.org/abs/1603.05027v3) | 15
**ResNeXt**. Aggregated Residual Transformations for Deep Neural Networks | Xie et al. | 2016 | [1611.05431v2](https://arxiv.org/abs/1611.05431v2) | 10
**Wide ResNet**. Wide Residual Networks | Zagoruyko & Komodakis | 2016 | [1605.07146v4](https://arxiv.org/abs/1605.07146v4) | 15
**Xception**. Xception: Deep Learning with Depthwise Separable Convolutions | Chollet | 2016 | [1610.02357v3](https://arxiv.org/abs/1610.02357v3) | 8
**YOLO9000**. YOLO9000: Better, Faster, Stronger | Redmon & Farhadi | 2016 | [1612.08242v1](https://arxiv.org/abs/1612.08242v1) | 9
**Faster R-CNN**. Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks | Ren et al. | 2015 | [1506.01497v3](https://arxiv.org/abs/1506.01497v3) | 14
**Inception v3**. Rethinking the Inception Architecture for Computer Vision | Szegedy et al. | 2015 | [1512.00567v3](https://arxiv.org/abs/1512.00567v3) | 10
**ResNet**. Deep Residual Learning for Image Recognition | He et al. | 2015 | [1512.03385v1](https://arxiv.org/abs/1512.03385v1) | 12
**SSD**. SSD: Single Shot MultiBox Detector | Liu et al. | 2015 | [1512.02325v5](https://arxiv.org/abs/1512.02325v5) | 17
**U-Net**. U-Net: Convolutional Networks for Biomedical Image Segmentation | Ronneberger et al. | 2015 | [1505.04597v1](https://arxiv.org/abs/1505.04597v1) | 8
**YOLO**. You Only Look Once: Unified, Real-Time Object Detection | Redmon et al. | 2015 | [1506.02640v5](https://arxiv.org/abs/1506.02640v5) | 10
**FCN**. Fully Convolutional Networks for Semantic Segmentation | Long et al. | 2014 | [1411.4038v2](https://arxiv.org/abs/1411.4038v2) | 10
**GoogLeNet**. Going Deeper with Convolutions | Szegedy et al. | 2014 | [1409.4842v1](https://arxiv.org/abs/1409.4842v1) | 12
**VGG**. Very Deep Convolutional Networks for Large-Scale Image Recognition | Simonyan & Zisserman | 2014 | [1409.1556v6](https://arxiv.org/abs/1409.1556v6) | 14

## Оптимизация

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**FlashOptim**. FlashOptim: Optimizers for Memory-Efficient Training | Ortiz et al. | 2026 | [2602.23349v2](https://arxiv.org/abs/2602.23349v2) | 15
**LLM Optimization**. Navigating LLM Valley: From AdamW to Memory-Efficient and Matrix-Based Optimizers | Ranganath | 2026 | [2605.09176v1](https://arxiv.org/abs/2605.09176v1) | 65
**OmniOpt**. OmniOpt: Taxonomy, Geometry, and Benchmarking of Modern Optimizers | Li et al. | 2026 | [2607.04033v1](https://arxiv.org/abs/2607.04033v1) | 91
**Tabular Optimizers**. Benchmarking Optimizers for MLPs in Tabular Deep Learning | Gorishniy et al. | 2026 | [2604.15297v2](https://arxiv.org/abs/2604.15297v2) | 18
**AdaMuon**. AdaMuon: Adaptive Muon Optimizer | Si et al. | 2025 | [2507.11005v3](https://arxiv.org/abs/2507.11005v3) | 18
**CARPS**. carps: A Framework for Comparing N Hyperparameter Optimizers on M Benchmarks | Benjamins et al. | 2025 | [2506.06143v2](https://arxiv.org/abs/2506.06143v2) | 35
**LLM Optimizer Benchmark**. Benchmarking Optimizers for Large Language Model Pretraining | Semenov et al. | 2025 | [2509.01440v1](https://arxiv.org/abs/2509.01440v1) | 73
**Muon Scaling**. Muon is Scalable for LLM Training | Liu et al. | 2025 | [2502.16982v1](https://arxiv.org/abs/2502.16982v1) | 19
**Quantized Muon**. Effective Quantization of Muon Optimizer States | Gupta et al. | 2025 | [2509.23106v3](https://arxiv.org/abs/2509.23106v3) | 16
**BAdam**. BAdam: A Memory Efficient Full Parameter Optimization Method for Large Language Models | Luo et al. | 2024 | [2404.02827v3](https://arxiv.org/abs/2404.02827v3) | 26
**GaLore**. GaLore: Memory-Efficient LLM Training by Gradient Low-Rank Projection | Zhao et al. | 2024 | [2403.03507v2](https://arxiv.org/abs/2403.03507v2) | 23
**MARS**. MARS: Unleashing the Power of Variance Reduction for Training Large Models | Yuan et al. | 2024 | [2411.10438v4](https://arxiv.org/abs/2411.10438v4) | 35
**NLP Optimizers**. Should I try multiple optimizers when fine-tuning pre-trained Transformers for NLP tasks? Should I tune their hyperparameters? | Gkouti et al. | 2024 | [2402.06948v1](https://arxiv.org/abs/2402.06948v1) | 20
**Schedule-Free**. The Road Less Scheduled | Defazio et al. | 2024 | [2405.15682v4](https://arxiv.org/abs/2405.15682v4) | 35
**SOAP**. SOAP: Improving and Stabilizing Shampoo using Adam | Vyas et al. | 2024 | [2409.11321v2](https://arxiv.org/abs/2409.11321v2) | 20
**4-bit Optimizers**. Memory Efficient Optimizers with 4-bit States | Li et al. | 2023 | [2309.01507v3](https://arxiv.org/abs/2309.01507v3) | 36
**D-Adaptation**. Learning-Rate-Free Learning by D-Adaptation | Defazio & Mishchenko | 2023 | [2301.07733v5](https://arxiv.org/abs/2301.07733v5) | 46
**Lion**. Symbolic Discovery of Optimization Algorithms | Chen et al. | 2023 | [2302.06675v4](https://arxiv.org/abs/2302.06675v4) | 30
**Prodigy**. Prodigy: An Expeditiously Adaptive Parameter-Free Learner | Mishchenko & Defazio | 2023 | [2306.06101v4](https://arxiv.org/abs/2306.06101v4) | 27
**Sophia**. Sophia: A Scalable Stochastic Second-order Optimizer for Language Model Pre-training | Liu et al. | 2023 | [2305.14342v4](https://arxiv.org/abs/2305.14342v4) | 32
**8-bit Optimizers**. 8-bit Optimizers via Block-wise Quantization | Dettmers et al. | 2021 | [2110.02861v2](https://arxiv.org/abs/2110.02861v2) | 20
**Optimizer Benchmark**. Descending through a Crowded Valley - Benchmarking Deep Learning Optimizers | Schmidt et al. | 2020 | [2007.01547v6](https://arxiv.org/abs/2007.01547v6) | 37
**SAM**. Sharpness-Aware Minimization for Efficiently Improving Generalization | Foret et al. | 2020 | [2010.01412v3](https://arxiv.org/abs/2010.01412v3) | 20
**AdaCliP**. AdaCliP: Adaptive Clipping for Private SGD | Pichapati et al. | 2019 | [1908.07643v2](https://arxiv.org/abs/1908.07643v2) | 19
**AMSGrad**. On the Convergence of Adam and Beyond | Reddi et al. | 2019 | [1904.09237v1](https://arxiv.org/abs/1904.09237v1) | 23
**Empirical Optimizer Comparisons**. On Empirical Comparisons of Optimizers for Deep Learning | Choi et al. | 2019 | [1910.05446v3](https://arxiv.org/abs/1910.05446v3) | 27
**Fixup**. Fixup Initialization: Residual Learning Without Normalization | Zhang et al. | 2019 | [1901.09321v2](https://arxiv.org/abs/1901.09321v2) | 16
**LAMB**. Large Batch Optimization for Deep Learning: Training BERT in 76 minutes | You et al. | 2019 | [1904.00962v5](https://arxiv.org/abs/1904.00962v5) | 37
**Lookahead**. Lookahead Optimizer: k steps forward, 1 step back | Zhang et al. | 2019 | [1907.08610v2](https://arxiv.org/abs/1907.08610v2) | 19
**RAdam**. On the Variance of the Adaptive Learning Rate and Beyond | Liu et al. | 2019 | [1908.03265v4](https://arxiv.org/abs/1908.03265v4) | 14
**RMSNorm**. Root Mean Square Layer Normalization | Zhang & Sennrich | 2019 | [1910.07467v1](https://arxiv.org/abs/1910.07467v1) | 14
**Adafactor**. Adafactor: Adaptive Learning Rates with Sublinear Memory Cost | Shazeer & Stern | 2018 | [1804.04235v1](https://arxiv.org/abs/1804.04235v1) | 9
**GroupNorm**. Group Normalization | Wu & He | 2018 | [1803.08494v3](https://arxiv.org/abs/1803.08494v3) | 10
**Shampoo**. Shampoo: Preconditioned Stochastic Tensor Optimization | Gupta et al. | 2018 | [1802.09568v2](https://arxiv.org/abs/1802.09568v2) | 21
**Training Hyperparameters**. A disciplined approach to neural network hyper-parameters: Part 1 -- learning rate, batch size, momentum, and weight decay | Smith | 2018 | [1803.09820v2](https://arxiv.org/abs/1803.09820v2) | 21
**AdamW**. Decoupled Weight Decay Regularization | Loshchilov & Hutter | 2017 | [1711.05101v3](https://arxiv.org/abs/1711.05101v3) | 19
**Batch Size vs LR**. Don't Decay the Learning Rate, Increase the Batch Size | Smith et al. | 2017 | [1711.00489v2](https://arxiv.org/abs/1711.00489v2) | 11
**LARS**. Large Batch Training of Convolutional Networks | You et al. | 2017 | [1708.03888v3](https://arxiv.org/abs/1708.03888v3) | 8
**Linear Scaling**. Accurate, Large Minibatch SGD: Training ImageNet in 1 Hour | Goyal et al. | 2017 | [1706.02677v2](https://arxiv.org/abs/1706.02677v2) | 12
**Super-Convergence**. Super-Convergence: Very Fast Training of Neural Networks Using Large Learning Rates | Smith & Topin | 2017 | [1708.07120v3](https://arxiv.org/abs/1708.07120v3) | 18
**Gradient Checkpointing**. Training Deep Nets with Sublinear Memory Cost | Chen et al. | 2016 | [1604.06174v2](https://arxiv.org/abs/1604.06174v2) | 12
**Hyperband**. Hyperband: A Novel Bandit-Based Approach to Hyperparameter Optimization | Li et al. | 2016 | [1603.06560v4](https://arxiv.org/abs/1603.06560v4) | 52
**Large Batch Training**. On Large-Batch Training for Deep Learning: Generalization Gap and Sharp Minima | Keskar et al. | 2016 | [1609.04836v2](https://arxiv.org/abs/1609.04836v2) | 16
**SGD Overview**. An overview of gradient descent optimization algorithms | Ruder | 2016 | [1609.04747v2](https://arxiv.org/abs/1609.04747v2) | 14
**SGDR**. SGDR: Stochastic Gradient Descent with Warm Restarts | Loshchilov & Hutter | 2016 | [1608.03983v5](https://arxiv.org/abs/1608.03983v5) | 16
**BatchNorm**. Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift | Ioffe & Szegedy | 2015 | [1502.03167v3](https://arxiv.org/abs/1502.03167v3) | 11
**Cyclical LR**. Cyclical Learning Rates for Training Neural Networks | Smith | 2015 | [1506.01186v6](https://arxiv.org/abs/1506.01186v6) | 10
**Adam**. Adam: A Method for Stochastic Optimization | Kingma & Ba | 2014 | [1412.6980v9](https://arxiv.org/abs/1412.6980v9) | 15
**Practical Bayesian Optimization**. Practical Bayesian Optimization of Machine Learning Algorithms | Snoek et al. | 2012 | [1206.2944v2](https://arxiv.org/abs/1206.2944v2) | 12

## Адаптация

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**LoRA Theory**. LoRA vs. Full Fine-Tuning: A Theoretical Perspective | Zindari et al. | 2026 | [2605.19018v1](https://arxiv.org/abs/2605.19018v1) | 42
**PEFT-Bench**. PEFT-Bench: A Parameter-Efficient Fine-Tuning Methods Benchmark | Belanec et al. | 2025 | [2511.21285v3](https://arxiv.org/abs/2511.21285v3) | 20
**DeepSeekMath**. DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models | Shao et al. | 2024 | [2402.03300v3](https://arxiv.org/abs/2402.03300v3) | 30
**GeLoRA**. GeLoRA: Geometric Adaptive Ranks For Efficient LoRA Fine-tuning | Ed-dib et al. | 2024 | [2412.09250v3](https://arxiv.org/abs/2412.09250v3) | 23
**KTO**. KTO: Model Alignment as Prospect Theoretic Optimization | Ethayarajh et al. | 2024 | [2402.01306v5](https://arxiv.org/abs/2402.01306v5) | 21
**LoRA Retention**. LoRA Learns Less and Forgets Less | Biderman et al. | 2024 | [2405.09673v2](https://arxiv.org/abs/2405.09673v2) | 39
**LoRA vs Full Tuning**. LoRA vs Full Fine-tuning: An Illusion of Equivalence | Shuttleworth et al. | 2024 | [2410.21228v3](https://arxiv.org/abs/2410.21228v3) | 29
**LoRA+**. LoRA+: Efficient Low Rank Adaptation of Large Models | Hayou et al. | 2024 | [2402.12354v2](https://arxiv.org/abs/2402.12354v2) | 24
**LoRA-Pro**. LoRA-Pro: Are Low-Rank Adapters Properly Optimized? | Wang et al. | 2024 | [2407.18242v3](https://arxiv.org/abs/2407.18242v3) | 22
**ORPO**. ORPO: Monolithic Preference Optimization without Reference Model | Hong et al. | 2024 | [2403.07691v2](https://arxiv.org/abs/2403.07691v2) | 22
**PiSSA**. PiSSA: Principal Singular Values and Singular Vectors Adaptation of Large Language Models | Meng et al. | 2024 | [2404.02948v4](https://arxiv.org/abs/2404.02948v4) | 34
**SimPO**. SimPO: Simple Preference Optimization with a Reference-Free Reward | Meng et al. | 2024 | [2405.14734v3](https://arxiv.org/abs/2405.14734v3) | 32
**DPO**. Direct Preference Optimization: Your Language Model is Secretly a Reward Model | Rafailov et al. | 2023 | [2305.18290v3](https://arxiv.org/abs/2305.18290v3) | 27
**IPO**. A General Theoretical Paradigm to Understand Learning from Human Preferences | Azar et al. | 2023 | [2310.12036v2](https://arxiv.org/abs/2310.12036v2) | 13
**LLaMA-Adapter**. LLaMA-Adapter: Efficient Fine-tuning of Language Models with Zero-init Attention | Zhang et al. | 2023 | [2303.16199v3](https://arxiv.org/abs/2303.16199v3) | 30
**LoftQ**. LoftQ: LoRA-Fine-Tuning-Aware Quantization for Large Language Models | Li et al. | 2023 | [2310.08659v4](https://arxiv.org/abs/2310.08659v4) | 23
**MODPO**. Beyond One-Preference-Fits-All Alignment: Multi-Objective Direct Preference Optimization | Zhou et al. | 2023 | [2310.03708v4](https://arxiv.org/abs/2310.03708v4) | 28
**PEFT Survey**. Parameter-Efficient Fine-Tuning Methods for Pretrained Language Models: A Critical Review and Assessment | Xu et al. | 2023 | [2312.12148v1](https://arxiv.org/abs/2312.12148v1) | 20
**QLoRA**. QLoRA: Efficient Finetuning of Quantized LLMs | Dettmers et al. | 2023 | [2305.14314v1](https://arxiv.org/abs/2305.14314v1) | 26
**VeRA**. VeRA: Vector-based Random Matrix Adaptation | Kopiczko et al. | 2023 | [2310.11454v2](https://arxiv.org/abs/2310.11454v2) | 21
**FLAN**. Scaling Instruction-Finetuned Language Models | Chung et al. | 2022 | [2210.11416v5](https://arxiv.org/abs/2210.11416v5) | 54
**IA³**. Few-Shot Parameter-Efficient Fine-Tuning is Better and Cheaper than In-Context Learning | Liu et al. | 2022 | [2205.05638v2](https://arxiv.org/abs/2205.05638v2) | 23
**InstructGPT**. Training language models to follow instructions with human feedback | Ouyang et al. | 2022 | [2203.02155v1](https://arxiv.org/abs/2203.02155v1) | 68
**Self-Instruct**. Self-Instruct: Aligning Language Models with Self-Generated Instructions | Wang et al. | 2022 | [2212.10560v2](https://arxiv.org/abs/2212.10560v2) | 23
**FLAN v1**. Finetuned Language Models Are Zero-Shot Learners | Wei et al. | 2021 | [2109.01652v5](https://arxiv.org/abs/2109.01652v5) | 46
**LoRA**. LoRA: Low-Rank Adaptation of Large Language Models | Hu et al. | 2021 | [2106.09685v2](https://arxiv.org/abs/2106.09685v2) | 26
**P-Tuning v2**. P-Tuning v2: Prompt Tuning Can Be Comparable to Fine-tuning Universally Across Scales and Tasks | Liu et al. | 2021 | [2110.07602v3](https://arxiv.org/abs/2110.07602v3) | 8
**Prefix Tuning**. Prefix-Tuning: Optimizing Continuous Prompts for Generation | Li & Liang | 2021 | [2101.00190v1](https://arxiv.org/abs/2101.00190v1) | 15
**Prompt Tuning**. The Power of Scale for Parameter-Efficient Prompt Tuning | Lester et al. | 2021 | [2104.08691v2](https://arxiv.org/abs/2104.08691v2) | 15
**T0**. Multitask Prompted Training Enables Zero-Shot Task Generalization | Sanh et al. | 2021 | [2110.08207v3](https://arxiv.org/abs/2110.08207v3) | 216

## Генеративные модели

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**StyleGAN3**. Alias-Free Generative Adversarial Networks | Karras et al. | 2021 | [2106.12423v4](https://arxiv.org/abs/2106.12423v4) | 31
**VQGAN**. Taming Transformers for High-Resolution Image Synthesis | Esser et al. | 2020 | [2012.09841v3](https://arxiv.org/abs/2012.09841v3) | 52
**StyleGAN2**. Analyzing and Improving the Image Quality of StyleGAN | Karras et al. | 2019 | [1912.04958v2](https://arxiv.org/abs/1912.04958v2) | 21
**VQ-VAE-2**. Generating Diverse High-Fidelity Images with VQ-VAE-2 | Razavi et al. | 2019 | [1906.00446v1](https://arxiv.org/abs/1906.00446v1) | 15
**BigGAN**. Large Scale GAN Training for High Fidelity Natural Image Synthesis | Brock et al. | 2018 | [1809.11096v2](https://arxiv.org/abs/1809.11096v2) | 35
**Glow**. Glow: Generative Flow with Invertible 1x1 Convolutions | Kingma & Dhariwal | 2018 | [1807.03039v2](https://arxiv.org/abs/1807.03039v2) | 15
**Neural ODE**. Neural Ordinary Differential Equations | Chen et al. | 2018 | [1806.07366v6](https://arxiv.org/abs/1806.07366v6) | 19
**StyleGAN**. A Style-Based Generator Architecture for Generative Adversarial Networks | Karras et al. | 2018 | [1812.04948v3](https://arxiv.org/abs/1812.04948v3) | 12
**CycleGAN**. Unpaired Image-to-Image Translation using Cycle-Consistent Adversarial Networks | Zhu et al. | 2017 | [1703.10593v7](https://arxiv.org/abs/1703.10593v7) | 18
**Progressive GAN**. Progressive Growing of GANs for Improved Quality, Stability, and Variation | Karras et al. | 2017 | [1710.10196v3](https://arxiv.org/abs/1710.10196v3) | 26
**VQ-VAE**. Neural Discrete Representation Learning | Oord et al. | 2017 | [1711.00937v2](https://arxiv.org/abs/1711.00937v2) | 11
**WGAN**. Wasserstein GAN | Arjovsky et al. | 2017 | [1701.07875v3](https://arxiv.org/abs/1701.07875v3) | 32
**WGAN-GP**. Improved Training of Wasserstein GANs | Gulrajani et al. | 2017 | [1704.00028v3](https://arxiv.org/abs/1704.00028v3) | 20
**Pix2Pix**. Image-to-Image Translation with Conditional Adversarial Networks | Isola et al. | 2016 | [1611.07004v3](https://arxiv.org/abs/1611.07004v3) | 17
**PixelCNN**. Conditional Image Generation with PixelCNN Decoders | Oord et al. | 2016 | [1606.05328v2](https://arxiv.org/abs/1606.05328v2) | 13
**PixelRNN**. Pixel Recurrent Neural Networks | Oord et al. | 2016 | [1601.06759v3](https://arxiv.org/abs/1601.06759v3) | 11
**Real NVP**. Density estimation using Real NVP | Dinh et al. | 2016 | [1605.08803v3](https://arxiv.org/abs/1605.08803v3) | 32
**DCGAN**. Unsupervised Representation Learning with Deep Convolutional Generative Adversarial Networks | Radford et al. | 2015 | [1511.06434v2](https://arxiv.org/abs/1511.06434v2) | 16
**Conditional GAN**. Conditional Generative Adversarial Nets | Mirza & Osindero | 2014 | [1411.1784v1](https://arxiv.org/abs/1411.1784v1) | 7
**GAN**. Generative Adversarial Networks | Goodfellow et al. | 2014 | [1406.2661v1](https://arxiv.org/abs/1406.2661v1) | 9
**VAE**. Auto-Encoding Variational Bayes | Kingma & Welling | 2013 | [1312.6114v11](https://arxiv.org/abs/1312.6114v11) | 14

## Мультимодальные модели

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**Qwen2.5-VL**. Qwen2.5-VL Technical Report | Bai et al. | 2025 | [2502.13923v1](https://arxiv.org/abs/2502.13923v1) | 23
**SigLIP 2**. SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features | Tschannen et al. | 2025 | [2502.14786v1](https://arxiv.org/abs/2502.14786v1) | 20
**LLaVA-OneVision**. LLaVA-OneVision: Easy Visual Task Transfer | Li et al. | 2024 | [2408.03326v3](https://arxiv.org/abs/2408.03326v3) | 43
**LLaVA-Video**. LLaVA-Video: Video Instruction Tuning With Synthetic Data | Zhang et al. | 2024 | [2410.02713v3](https://arxiv.org/abs/2410.02713v3) | 24
**Qwen2-VL**. Qwen2-VL: Enhancing Vision-Language Model's Perception of the World at Any Resolution | Wang et al. | 2024 | [2409.12191v2](https://arxiv.org/abs/2409.12191v2) | 52
**BLIP-2**. BLIP-2: Bootstrapping Language-Image Pre-training with Frozen Image Encoders and Large Language Models | Li et al. | 2023 | [2301.12597v3](https://arxiv.org/abs/2301.12597v3) | 13
**EVA-CLIP**. EVA-CLIP: Improved Training Techniques for CLIP at Scale | Sun et al. | 2023 | [2303.15389v1](https://arxiv.org/abs/2303.15389v1) | 7
**ImageBind**. ImageBind: One Embedding Space To Bind Them All | Girdhar et al. | 2023 | [2305.05665v2](https://arxiv.org/abs/2305.05665v2) | 15
**LLaVA**. Visual Instruction Tuning | Liu et al. | 2023 | [2304.08485v2](https://arxiv.org/abs/2304.08485v2) | 25
**LLaVA-1.5**. Improved Baselines with Visual Instruction Tuning | Liu et al. | 2023 | [2310.03744v2](https://arxiv.org/abs/2310.03744v2) | 15
**Qwen-VL**. Qwen-VL: A Versatile Vision-Language Model for Understanding, Localization, Text Reading, and Beyond | Bai et al. | 2023 | [2308.12966v3](https://arxiv.org/abs/2308.12966v3) | 24
**SigLIP**. Sigmoid Loss for Language Image Pre-Training | Zhai et al. | 2023 | [2303.15343v4](https://arxiv.org/abs/2303.15343v4) | 17
**ViT-22B**. Scaling Vision Transformers to 22 Billion Parameters | Dehghani et al. | 2023 | [2302.05442v1](https://arxiv.org/abs/2302.05442v1) | 41
**BLIP**. BLIP: Bootstrapping Language-Image Pre-training for Unified Vision-Language Understanding and Generation | Li et al. | 2022 | [2201.12086v2](https://arxiv.org/abs/2201.12086v2) | 12
**Flamingo**. Flamingo: a Visual Language Model for Few-Shot Learning | Alayrac et al. | 2022 | [2204.14198v2](https://arxiv.org/abs/2204.14198v2) | 54
**Whisper**. Robust Speech Recognition via Large-Scale Weak Supervision | Radford et al. | 2022 | [2212.04356v1](https://arxiv.org/abs/2212.04356v1) | 28
**CLIP**. Learning Transferable Visual Models From Natural Language Supervision | Radford et al. | 2021 | [2103.00020v1](https://arxiv.org/abs/2103.00020v1) | 48
**DALL·E**. Zero-Shot Text-to-Image Generation | Ramesh et al. | 2021 | [2102.12092v2](https://arxiv.org/abs/2102.12092v2) | 20
**HuBERT**. HuBERT: Self-Supervised Speech Representation Learning by Masked Prediction of Hidden Units | Hsu et al. | 2021 | [2106.07447v1](https://arxiv.org/abs/2106.07447v1) | 10
**wav2vec 2.0**. wav2vec 2.0: A Framework for Self-Supervised Learning of Speech Representations | Baevski et al. | 2020 | [2006.11477v3](https://arxiv.org/abs/2006.11477v3) | 19

## Обучение с подкреплением

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**DreamerV3**. Mastering Diverse Domains through World Models | Hafner et al. | 2023 | [2301.04104v2](https://arxiv.org/abs/2301.04104v2) | 40
**Decision Transformer**. Decision Transformer: Reinforcement Learning via Sequence Modeling | Chen et al. | 2021 | [2106.01345v2](https://arxiv.org/abs/2106.01345v2) | 21
**IQL**. Offline Reinforcement Learning with Implicit Q-Learning | Kostrikov et al. | 2021 | [2110.06169v1](https://arxiv.org/abs/2110.06169v1) | 13
**DreamerV2**. Mastering Atari with Discrete World Models | Hafner et al. | 2020 | [2010.02193v4](https://arxiv.org/abs/2010.02193v4) | 26
**Dreamer**. Dream to Control: Learning Behaviors by Latent Imagination | Hafner et al. | 2019 | [1912.01603v3](https://arxiv.org/abs/1912.01603v3) | 20
**MuZero**. Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model | Schrittwieser et al. | 2019 | [1911.08265v2](https://arxiv.org/abs/1911.08265v2) | 21
**SAC**. Soft Actor-Critic: Off-Policy Maximum Entropy Deep Reinforcement Learning with a Stochastic Actor | Haarnoja et al. | 2018 | [1801.01290v2](https://arxiv.org/abs/1801.01290v2) | 14
**TD3**. Addressing Function Approximation Error in Actor-Critic Methods | Fujimoto et al. | 2018 | [1802.09477v3](https://arxiv.org/abs/1802.09477v3) | 15
**AlphaZero**. Mastering Chess and Shogi by Self-Play with a General Reinforcement Learning Algorithm | Silver et al. | 2017 | [1712.01815v1](https://arxiv.org/abs/1712.01815v1) | 19
**Human Preferences**. Deep reinforcement learning from human preferences | Christiano et al. | 2017 | [1706.03741v4](https://arxiv.org/abs/1706.03741v4) | 17
**PPO**. Proximal Policy Optimization Algorithms | Schulman et al. | 2017 | [1707.06347v2](https://arxiv.org/abs/1707.06347v2) | 12
**Rainbow**. Rainbow: Combining Improvements in Deep Reinforcement Learning | Hessel et al. | 2017 | [1710.02298v1](https://arxiv.org/abs/1710.02298v1) | 14
**A3C**. Asynchronous Methods for Deep Reinforcement Learning | Mnih et al. | 2016 | [1602.01783v2](https://arxiv.org/abs/1602.01783v2) | 19
**DDPG**. Continuous control with deep reinforcement learning | Lillicrap et al. | 2015 | [1509.02971v6](https://arxiv.org/abs/1509.02971v6) | 14
**Double DQN**. Deep Reinforcement Learning with Double Q-learning | Hasselt et al. | 2015 | [1509.06461v3](https://arxiv.org/abs/1509.06461v3) | 13
**Dueling Networks**. Dueling Network Architectures for Deep Reinforcement Learning | Wang et al. | 2015 | [1511.06581v3](https://arxiv.org/abs/1511.06581v3) | 15
**TRPO**. Trust Region Policy Optimization | Schulman et al. | 2015 | [1502.05477v5](https://arxiv.org/abs/1502.05477v5) | 16
**DQN**. Playing Atari with Deep Reinforcement Learning | Mnih et al. | 2013 | [1312.5602v1](https://arxiv.org/abs/1312.5602v1) | 9

## Эффективное обучение

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**ChunkFT**. ChunkFT: Byte-Streamed Optimization for Memory-Efficient Full Fine-Tuning | Liu et al. | 2026 | [2605.21177v1](https://arxiv.org/abs/2605.21177v1) | 34
**LCSB**. LCSB: Layer-Cyclic Selective Backpropagation for Memory-Efficient On-Device LLM Fine-Tuning | Park et al. | 2026 | [2602.13073v1](https://arxiv.org/abs/2602.13073v1) | 12
**EMLoC**. EMLoC: Emulator-based Memory-efficient Fine-tuning with LoRA Correction | Lin et al. | 2025 | [2506.12015v2](https://arxiv.org/abs/2506.12015v2) | 20
**COAT**. COAT: Compressing Optimizer states and Activation for Memory-Efficient FP8 Training | Xi et al. | 2024 | [2410.19313v3](https://arxiv.org/abs/2410.19313v3) | 22
**DoRA**. DoRA: Weight-Decomposed Low-Rank Adaptation | Liu et al. | 2024 | [2402.09353v6](https://arxiv.org/abs/2402.09353v6) | 23
**FlashAttention-3**. FlashAttention-3: Fast and Accurate Attention with Asynchrony and Low-precision | Shah et al. | 2024 | [2407.08608v2](https://arxiv.org/abs/2407.08608v2) | 22
**LISA**. LISA: Layerwise Importance Sampling for Memory-Efficient Large Language Model Fine-Tuning | Pan et al. | 2024 | [2403.17919v4](https://arxiv.org/abs/2403.17919v4) | 24
**MEFT**. MEFT: Memory-Efficient Fine-Tuning through Sparse Adapter | Hao et al. | 2024 | [2406.04984v1](https://arxiv.org/abs/2406.04984v1) | 14
**AdaLoRA**. AdaLoRA: Adaptive Budget Allocation for Parameter-Efficient Fine-Tuning | Zhang et al. | 2023 | [2303.10512v2](https://arxiv.org/abs/2303.10512v2) | 17
**FlashAttention-2**. FlashAttention-2: Faster Attention with Better Parallelism and Work Partitioning | Dao | 2023 | [2307.08691v1](https://arxiv.org/abs/2307.08691v1) | 14
**GQA**. GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints | Ainslie et al. | 2023 | [2305.13245v3](https://arxiv.org/abs/2305.13245v3) | 7
**SlimFit**. SlimFit: Memory-Efficient Fine-Tuning of Transformer-based Models Using Training Dynamics | Ardakani et al. | 2023 | [2305.18513v1](https://arxiv.org/abs/2305.18513v1) | 19
**Sub-4-bit Tuning**. Memory-Efficient Fine-Tuning of Compressed Large Language Models via sub-4-bit Integer Quantization | Kim et al. | 2023 | [2305.14152v2](https://arxiv.org/abs/2305.14152v2) | 21
**FlashAttention**. FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness | Dao et al. | 2022 | [2205.14135v2](https://arxiv.org/abs/2205.14135v2) | 34
**RoFormer**. RoFormer: Enhanced Transformer with Rotary Position Embedding | Su et al. | 2021 | [2104.09864v5](https://arxiv.org/abs/2104.09864v5) | 14
**Adapters**. Parameter-Efficient Transfer Learning for NLP | Houlsby et al. | 2019 | [1902.00751v2](https://arxiv.org/abs/1902.00751v2) | 13
**ZeRO**. ZeRO: Memory Optimizations Toward Training Trillion Parameter Models | Rajbhandari et al. | 2019 | [1910.02054v3](https://arxiv.org/abs/1910.02054v3) | 24
**Mixed Precision**. Mixed Precision Training | Micikevicius et al. | 2017 | [1710.03740v3](https://arxiv.org/abs/1710.03740v3) | 12

## Квантизация и инференс

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**BitNet b1.58**. The Era of 1-bit LLMs: All Large Language Models are in 1.58 Bits | Ma et al. | 2024 | [2402.17764v1](https://arxiv.org/abs/2402.17764v1) | 8
**EAGLE**. EAGLE: Speculative Sampling Requires Rethinking Feature Uncertainty | Li et al. | 2024 | [2401.15077v3](https://arxiv.org/abs/2401.15077v3) | 13
**KIVI**. KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache | Liu et al. | 2024 | [2402.02750v2](https://arxiv.org/abs/2402.02750v2) | 15
**Medusa**. Medusa: Simple LLM Inference Acceleration Framework with Multiple Decoding Heads | Cai et al. | 2024 | [2401.10774v3](https://arxiv.org/abs/2401.10774v3) | 27
**SnapKV**. SnapKV: LLM Knows What You are Looking for Before Generation | Li et al. | 2024 | [2404.14469v2](https://arxiv.org/abs/2404.14469v2) | 17
**AWQ**. AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration | Lin et al. | 2023 | [2306.00978v6](https://arxiv.org/abs/2306.00978v6) | 15
**BitNet**. BitNet: Scaling 1-bit Transformers for Large Language Models | Wang et al. | 2023 | [2310.11453v1](https://arxiv.org/abs/2310.11453v1) | 14
**LLM-Pruner**. LLM-Pruner: On the Structural Pruning of Large Language Models | Ma et al. | 2023 | [2305.11627v3](https://arxiv.org/abs/2305.11627v3) | 20
**SparseGPT**. SparseGPT: Massive Language Models Can Be Accurately Pruned in One-Shot | Frantar & Alistarh | 2023 | [2301.00774v3](https://arxiv.org/abs/2301.00774v3) | 14
**Speculative Sampling**. Accelerating Large Language Model Decoding with Speculative Sampling | Chen et al. | 2023 | [2302.01318v1](https://arxiv.org/abs/2302.01318v1) | 11
**StreamingLLM**. Efficient Streaming Language Models with Attention Sinks | Xiao et al. | 2023 | [2309.17453v4](https://arxiv.org/abs/2309.17453v4) | 21
**vLLM**. Efficient Memory Management for Large Language Model Serving with PagedAttention | Kwon et al. | 2023 | [2309.06180v1](https://arxiv.org/abs/2309.06180v1) | 16
**Wanda**. A Simple and Effective Pruning Approach for Large Language Models | Sun et al. | 2023 | [2306.11695v3](https://arxiv.org/abs/2306.11695v3) | 23
**GPTQ**. GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers | Frantar et al. | 2022 | [2210.17323v2](https://arxiv.org/abs/2210.17323v2) | 16
**LLM.int8()**. LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale | Dettmers et al. | 2022 | [2208.07339v2](https://arxiv.org/abs/2208.07339v2) | 20
**SmoothQuant**. SmoothQuant: Accurate and Efficient Post-Training Quantization for Large Language Models | Xiao et al. | 2022 | [2211.10438v7](https://arxiv.org/abs/2211.10438v7) | 13
**Speculative Decoding**. Fast Inference from Transformers via Speculative Decoding | Leviathan et al. | 2022 | [2211.17192v2](https://arxiv.org/abs/2211.17192v2) | 13

## Оценка и рассуждения

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**Chatbot Arena**. Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference | Chiang et al. | 2024 | [2403.04132v1](https://arxiv.org/abs/2403.04132v1) | 29
**MT-Bench**. Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena | Zheng et al. | 2023 | [2306.05685v4](https://arxiv.org/abs/2306.05685v4) | 29
**Process Supervision**. Let's Verify Step by Step | Lightman et al. | 2023 | [2305.20050v1](https://arxiv.org/abs/2305.20050v1) | 29
**SWE-bench**. SWE-bench: Can Language Models Resolve Real-World GitHub Issues? | Jimenez et al. | 2023 | [2310.06770v3](https://arxiv.org/abs/2310.06770v3) | 52
**Toolformer**. Toolformer: Language Models Can Teach Themselves to Use Tools | Schick et al. | 2023 | [2302.04761v1](https://arxiv.org/abs/2302.04761v1) | 17
**Tree of Thoughts**. Tree of Thoughts: Deliberate Problem Solving with Large Language Models | Yao et al. | 2023 | [2305.10601v2](https://arxiv.org/abs/2305.10601v2) | 14
**BIG-bench**. Beyond the Imitation Game: Quantifying and extrapolating the capabilities of language models | Srivastava et al. | 2022 | [2206.04615v3](https://arxiv.org/abs/2206.04615v3) | 95
**Chain of Thought**. Chain-of-Thought Prompting Elicits Reasoning in Large Language Models | Wei et al. | 2022 | [2201.11903v6](https://arxiv.org/abs/2201.11903v6) | 43
**ReAct**. ReAct: Synergizing Reasoning and Acting in Language Models | Yao et al. | 2022 | [2210.03629v3](https://arxiv.org/abs/2210.03629v3) | 33
**Self-Consistency**. Self-Consistency Improves Chain of Thought Reasoning in Language Models | Wang et al. | 2022 | [2203.11171v4](https://arxiv.org/abs/2203.11171v4) | 24
**Zero-Shot CoT**. Large Language Models are Zero-Shot Reasoners | Kojima et al. | 2022 | [2205.11916v4](https://arxiv.org/abs/2205.11916v4) | 42
**GSM8K**. Training Verifiers to Solve Math Word Problems | Cobbe et al. | 2021 | [2110.14168v2](https://arxiv.org/abs/2110.14168v2) | 22
**MATH**. Measuring Mathematical Problem Solving With the MATH Dataset | Hendrycks et al. | 2021 | [2103.03874v2](https://arxiv.org/abs/2103.03874v2) | 22
**TruthfulQA**. TruthfulQA: Measuring How Models Mimic Human Falsehoods | Lin et al. | 2021 | [2109.07958v2](https://arxiv.org/abs/2109.07958v2) | 39
**MMLU**. Measuring Massive Multitask Language Understanding | Hendrycks et al. | 2020 | [2009.03300v3](https://arxiv.org/abs/2009.03300v3) | 27

## Классические методы и оценка

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**TabPFN**. TabPFN: A Transformer That Solves Small Tabular Classification Problems in a Second | Hollmann et al. | 2022 | [2207.01848v6](https://arxiv.org/abs/2207.01848v6) | 37
**Trees vs Deep Learning**. Why do tree-based models still outperform deep learning on tabular data? | Grinsztajn et al. | 2022 | [2207.08815v1](https://arxiv.org/abs/2207.08815v1) | 33
**ResNet Tabular**. Revisiting Deep Learning Models for Tabular Data | Gorishniy et al. | 2021 | [2106.11959v5](https://arxiv.org/abs/2106.11959v5) | 25
**TabTransformer**. TabTransformer: Tabular Data Modeling Using Contextual Embeddings | Huang et al. | 2020 | [2012.06678v1](https://arxiv.org/abs/2012.06678v1) | 17
**TabNet**. TabNet: Attentive Interpretable Tabular Learning | Arik & Pfister | 2019 | [1908.07442v5](https://arxiv.org/abs/1908.07442v5) | 13
**Model Selection**. Model Evaluation, Model Selection, and Algorithm Selection in Machine Learning | Raschka | 2018 | [1811.12808v3](https://arxiv.org/abs/1811.12808v3) | 49
**UMAP**. UMAP: Uniform Manifold Approximation and Projection for Dimension Reduction | McInnes et al. | 2018 | [1802.03426v3](https://arxiv.org/abs/1802.03426v3) | 63
**Calibration**. On Calibration of Modern Neural Networks | Guo et al. | 2017 | [1706.04599v2](https://arxiv.org/abs/1706.04599v2) | 14
**CatBoost**. CatBoost: unbiased boosting with categorical features | Prokhorenkova et al. | 2017 | [1706.09516v5](https://arxiv.org/abs/1706.09516v5) | 23
**DeepLIFT**. Learning Important Features Through Propagating Activation Differences | Shrikumar et al. | 2017 | [1704.02685v2](https://arxiv.org/abs/1704.02685v2) | 9
**SHAP**. A Unified Approach to Interpreting Model Predictions | Lundberg & Lee | 2017 | [1705.07874v2](https://arxiv.org/abs/1705.07874v2) | 10
**Grad-CAM**. Grad-CAM: Visual Explanations from Deep Networks via Gradient-based Localization | Selvaraju et al. | 2016 | [1610.02391v4](https://arxiv.org/abs/1610.02391v4) | 23
**LIME**. "Why Should I Trust You?": Explaining the Predictions of Any Classifier | Ribeiro et al. | 2016 | [1602.04938v3](https://arxiv.org/abs/1602.04938v3) | 10
**XGBoost**. XGBoost: A Scalable Tree Boosting System | Chen & Guestrin | 2016 | [1603.02754v3](https://arxiv.org/abs/1603.02754v3) | 13

## Диффузионные языковые модели

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**Block Diffusion**. Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models | Arriola et al. | 2025 | [2503.09573v3](https://arxiv.org/abs/2503.09573v3) | 28
**Dream**. Dream 7B: Diffusion Large Language Models | Ye et al. | 2025 | [2508.15487v1](https://arxiv.org/abs/2508.15487v1) | 17
**LLaDA**. Large Language Diffusion Models | Nie et al. | 2025 | [2502.09992v3](https://arxiv.org/abs/2502.09992v3) | 33
**Masked Diffusion**. Simplified and Generalized Masked Diffusion for Discrete Data | Shi et al. | 2024 | [2406.04329v4](https://arxiv.org/abs/2406.04329v4) | 32
**MDLM**. Simple and Effective Masked Diffusion Language Models | Sahoo et al. | 2024 | [2406.07524v2](https://arxiv.org/abs/2406.07524v2) | 49
**Scaling Masked Diffusion**. Scaling up Masked Diffusion Models on Text | Nie et al. | 2024 | [2410.18514v3](https://arxiv.org/abs/2410.18514v3) | 24
**Unified Discrete Diffusion**. Unified Discrete Diffusion for Categorical Data | Zhao et al. | 2024 | [2402.03701v2](https://arxiv.org/abs/2402.03701v2) | 32
**SEDD**. Discrete Diffusion Modeling by Estimating the Ratios of the Data Distribution | Lou et al. | 2023 | [2310.16834v3](https://arxiv.org/abs/2310.16834v3) | 30
**Soft-Masked Noise**. A Cheaper and Better Diffusion Language Model with Soft-Masked Noise | Chen et al. | 2023 | [2304.04746v1](https://arxiv.org/abs/2304.04746v1) | 13
**DiffuSeq**. DiffuSeq: Sequence to Sequence Text Generation with Diffusion Models | Gong et al. | 2022 | [2210.08933v3](https://arxiv.org/abs/2210.08933v3) | 20
**Diffusion-LM**. Diffusion-LM Improves Controllable Text Generation | Li et al. | 2022 | [2205.14217v1](https://arxiv.org/abs/2205.14217v1) | 25
**DiffusionBERT**. DiffusionBERT: Improving Generative Masked Language Models with Diffusion Models | He et al. | 2022 | [2211.15029v2](https://arxiv.org/abs/2211.15029v2) | 10
**D3PM**. Structured Denoising Diffusion Models in Discrete State-Spaces | Austin et al. | 2021 | [2107.03006v3](https://arxiv.org/abs/2107.03006v3) | 33

## Графовые модели

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**Graphormer**. Do Transformers Really Perform Bad for Graph Representation? | Ying et al. | 2021 | [2106.05234v5](https://arxiv.org/abs/2106.05234v5) | 19
**OGB**. Open Graph Benchmark: Datasets for Machine Learning on Graphs | Hu et al. | 2020 | [2005.00687v7](https://arxiv.org/abs/2005.00687v7) | 34
**GIN**. How Powerful are Graph Neural Networks? | Xu et al. | 2018 | [1810.00826v3](https://arxiv.org/abs/1810.00826v3) | 17
**GNN Survey**. Graph Neural Networks: A Review of Methods and Applications | Zhou et al. | 2018 | [1812.08434v6](https://arxiv.org/abs/1812.08434v6) | 26
**Relational Inductive Biases**. Relational inductive biases, deep learning, and graph networks | Battaglia et al. | 2018 | [1806.01261v3](https://arxiv.org/abs/1806.01261v3) | 40
**GAT**. Graph Attention Networks | Veličković et al. | 2017 | [1710.10903v3](https://arxiv.org/abs/1710.10903v3) | 12
**GraphSAGE**. Inductive Representation Learning on Large Graphs | Hamilton et al. | 2017 | [1706.02216v4](https://arxiv.org/abs/1706.02216v4) | 19
**GCN**. Semi-Supervised Classification with Graph Convolutional Networks | Kipf & Welling | 2016 | [1609.02907v4](https://arxiv.org/abs/1609.02907v4) | 14
**node2vec**. node2vec: Scalable Feature Learning for Networks | Grover & Leskovec | 2016 | [1607.00653v1](https://arxiv.org/abs/1607.00653v1) | 10
**DeepWalk**. DeepWalk: Online Learning of Social Representations | Perozzi et al. | 2014 | [1403.6652v2](https://arxiv.org/abs/1403.6652v2) | 10
