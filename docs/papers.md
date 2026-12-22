# Каталог статей

1 243 публикации по машинному обучению, 31 540 страниц PDF и 121 146 фрагментов текста. Подборка включает исходные описания методов, сравнения и отчёты об экспериментах. Для отбора публикаций и проверки метаданных использовался Codex.

В таблицах указан год первой публикации на arXiv. Ссылки открывают версии, по которым построен индекс. Полные списки авторов доступны на arXiv, номера версий и SHA-256 файлов — в [papers.json](../papers.json). Темы помогают просматривать каталог. Поиск охватывает все загруженные работы.

## С чего начать

Разобраться в линейном внимании помогут [Linear Transformer](https://arxiv.org/abs/2006.16236v3) и [Performer](https://arxiv.org/abs/2009.14794v4). В первой работе показана роль ассоциативности матричного умножения. Во второй описана аппроксимация с помощью случайных признаков. В [GLA](https://arxiv.org/abs/2312.06635v6), [DeltaNet](https://arxiv.org/abs/2406.06484v6) и [Gated DeltaNet](https://arxiv.org/abs/2412.06464v3) можно сравнить способы обновления памяти.

Для вопроса об архитектурах языковых моделей пригодятся [Transformer](https://arxiv.org/abs/1706.03762v7), [LLaMA](https://arxiv.org/abs/2302.13971v1) и [Gemma 4](https://arxiv.org/abs/2607.02770v2). Отдельно можно посмотреть на группировку голов в [GQA](https://arxiv.org/abs/2305.13245v3), выбор экспертов в [Mixtral](https://arxiv.org/abs/2401.04088v1) и [DeepSeekMoE](https://arxiv.org/abs/2401.06066v1), а также на модели пространства состояний в [Mamba](https://arxiv.org/abs/2312.00752v2).

Для сравнения оптимизаторов начни с [Adam](https://arxiv.org/abs/1412.6980v9) и [AdamW](https://arxiv.org/abs/1711.05101v3). В [Adafactor](https://arxiv.org/abs/1804.04235v1) авторы предлагают экономить память при оценке вторых моментов. Другие способы учёта кривизны разбирают [K-FAC](https://arxiv.org/abs/1503.05671v7) и [Sophia](https://arxiv.org/abs/2305.14342v4).

Основы диффузии описаны в [DDPM](https://arxiv.org/abs/2006.11239v2) и [Score SDE](https://arxiv.org/abs/2011.13456v2). Для вопроса об ускорении генерации сравни [DDIM](https://arxiv.org/abs/2010.02502v4) и [DPM-Solver](https://arxiv.org/abs/2206.00927v3). Для изучения генеративных потоков подойдут [Flow Matching](https://arxiv.org/abs/2210.02747v2) и [Rectified Flow](https://arxiv.org/abs/2209.03003v1).

Для примера про оптимизатор полезно сопоставить три работы.

- **Optimizers for Diffusion Models: A Controlled Benchmark** ([2609.23055v1](https://arxiv.org/abs/2609.23055v1)). Сравнение семи оптимизаторов в четырёх постановках. Обсуждение выбора на странице 9.
- **Scalable Diffusion Models with Transformers** ([2212.09748v2](https://arxiv.org/abs/2212.09748v2)). Обучение DiT на ImageNet. Выбор оптимизатора и параметры на страницах 5–6.
- **Scaling Muon for Diffusion Transformers** ([2608.20818v3](https://arxiv.org/abs/2608.20818v3)). Для обучения авторы использовали GPIC-Full, что указано на странице 5. На странице 7 они сопоставляют качество генерации и затраты времени.

## Состав подборки

Тема | Статей | Страниц PDF
--- | ---: | ---:
[Диффузионные модели](papers.md#диффузионные-модели) | 180 | 4 193
[Внимание и длинный контекст](papers.md#внимание-и-длинный-контекст) | 177 | 4 281
[Языковые модели](papers.md#языковые-модели) | 161 | 5 398
[Оптимизация](papers.md#оптимизация) | 144 | 3 860
[Поиск и RAG](papers.md#поиск-и-rag) | 85 | 1 394
[Компьютерное зрение](papers.md#компьютерное-зрение) | 84 | 1 425
[Адаптация](papers.md#адаптация) | 50 | 1 629
[Мультимодальные модели](papers.md#мультимодальные-модели) | 43 | 1 187
[Flow Matching и генеративные потоки](papers.md#flow-matching-и-генеративные-потоки) | 41 | 1 379
[Смеси экспертов](papers.md#смеси-экспертов) | 38 | 845
[Эффективное обучение](papers.md#эффективное-обучение) | 37 | 764
[Оценка и рассуждения](papers.md#оценка-и-рассуждения) | 32 | 1 142
[Квантизация и инференс](papers.md#квантизация-и-инференс) | 26 | 492
[Обучение с подкреплением](papers.md#обучение-с-подкреплением) | 25 | 516
[Генерация видео](papers.md#генерация-видео) | 23 | 518
[Классические методы и оценка](papers.md#классические-методы-и-оценка) | 23 | 627
[Генеративные модели](papers.md#генеративные-модели) | 21 | 426
[Диффузионные языковые модели](papers.md#диффузионные-языковые-модели) | 19 | 505
[Графовые модели](papers.md#графовые-модели) | 13 | 251
[Агенты и инструменты](papers.md#агенты-и-инструменты) | 10 | 294
[Аудио и речь](papers.md#аудио-и-речь) | 7 | 327
[Временные ряды](papers.md#временные-ряды) | 4 | 87
**Всего** | **1 243** | **31 540**

## Диффузионные модели

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**AdaDiff**. AdaDiff: Adaptive Step Selection for Fast Diffusion Models | Zhang et al. | 2023 | [2311.14768v2](https://arxiv.org/abs/2311.14768v2) | 10
**AdaLN-Zero**. Unveiling the Secret of AdaLN-Zero in Diffusion Transformer | Zhu et al. | 2026 | [2608.09438v2](https://arxiv.org/abs/2608.09438v2) | 23
**AdaptiveLoad**. AdaptiveLoad: Towards Efficient Video Diffusion Transformer Training | Guo et al. | 2026 | [2605.17923v1](https://arxiv.org/abs/2605.17923v1) | 10
**Adjoint Matching**. Efficient Adjoint Matching for Fine-tuning Diffusion Models | Shin et al. | 2026 | [2605.11480v3](https://arxiv.org/abs/2605.11480v3) | 22
**ADM**. Diffusion Models Beat GANs on Image Synthesis | Dhariwal & Nichol | 2021 | [2105.05233v4](https://arxiv.org/abs/2105.05233v4) | 44
**Align Your Steps**. Align Your Steps: Optimizing Sampling Schedules in Diffusion Models | Sabour et al. | 2024 | [2404.14507v1](https://arxiv.org/abs/2404.14507v1) | 29
**AnimateDiff**. AnimateDiff: Animate Your Personalized Text-to-Image Diffusion Models without Specific Tuning | Guo et al. | 2023 | [2307.04725v2](https://arxiv.org/abs/2307.04725v2) | 13
**AsyncDiff**. AsyncDiff: Parallelizing Diffusion Models by Asynchronous Denoising | Chen et al. | 2024 | [2406.06911v3](https://arxiv.org/abs/2406.06911v3) | 19
**Asyrp**. Diffusion Models already have a Semantic Latent Space | Kwon et al. | 2022 | [2210.10960v2](https://arxiv.org/abs/2210.10960v2) | 35
**Bidirectional Diffusion Mamba**. Scaling Diffusion Mamba with Bidirectional SSMs for Efficient Image and Video Generation | Mo & Tian | 2024 | [2405.15881v1](https://arxiv.org/abs/2405.15881v1) | 11
**BK-SDM**. BK-SDM: A Lightweight, Fast, and Cheap Version of Stable Diffusion | Kim et al. | 2023 | [2305.15798v4](https://arxiv.org/abs/2305.15798v4) | 34
**Blended Diffusion**. Blended Diffusion for Text-driven Editing of Natural Images | Avrahami et al. | 2021 | [2111.14818v2](https://arxiv.org/abs/2111.14818v2) | 32
**Cascaded Diffusion**. Cascaded Diffusion Models for High Fidelity Image Generation | Ho et al. | 2021 | [2106.15282v3](https://arxiv.org/abs/2106.15282v3) | 33
**CDM-QTA**. CDM-QTA: Quantized Training Acceleration for Efficient LoRA Fine-Tuning of Diffusion Model | Lu et al. | 2025 | [2504.07998v1](https://arxiv.org/abs/2504.07998v1) | 5
**Chest X-ray Latent Diffusion**. Cascaded Latent Diffusion Models for High-Resolution Chest X-ray Synthesis | Weber et al. | 2023 | [2303.11224v1](https://arxiv.org/abs/2303.11224v1) | 24
**Classifier-Free Guidance**. Classifier-Free Diffusion Guidance | Ho & Salimans | 2022 | [2207.12598v1](https://arxiv.org/abs/2207.12598v1) | 14
**Complete Diffusion Recipe**. A Complete Recipe for Diffusion Generative Models | Pandey & Mandt | 2023 | [2303.01748v2](https://arxiv.org/abs/2303.01748v2) | 45
**Composable Diffusion**. Compositional Visual Generation with Composable Diffusion Models | Liu et al. | 2022 | [2206.01714v6](https://arxiv.org/abs/2206.01714v6) | 30
**Conditioning Noise**. Conditioning noise is a free regularizer for LoRA fine-tuning: no pathology encoder required for diffusion-based artifact detection in histopathology | Moutselos & Maglogiannis | 2026 | [2609.16032v1](https://arxiv.org/abs/2609.16032v1) | 23
**Consistency Models**. Consistency Models | Song et al. | 2023 | [2303.01469v2](https://arxiv.org/abs/2303.01469v2) | 42
**Continuous Consistency**. Simplifying, Stabilizing and Scaling Continuous-Time Consistency Models | Lu & Song | 2024 | [2410.11081v2](https://arxiv.org/abs/2410.11081v2) | 39
**ControlNet**. Adding Conditional Control to Text-to-Image Diffusion Models | Zhang et al. | 2023 | [2302.05543v3](https://arxiv.org/abs/2302.05543v3) | 12
**Custom Diffusion**. Multi-Concept Customization of Text-to-Image Diffusion | Kumari et al. | 2022 | [2212.04488v2](https://arxiv.org/abs/2212.04488v2) | 26
**DALL·E 2**. Hierarchical Text-Conditional Image Generation with CLIP Latents | Ramesh et al. | 2022 | [2204.06125v1](https://arxiv.org/abs/2204.06125v1) | 27
**DanceGRPO**. DanceGRPO: Unleashing GRPO on Visual Generation | Xue et al. | 2025 | [2505.07818v4](https://arxiv.org/abs/2505.07818v4) | 30
**DDIM**. Denoising Diffusion Implicit Models | Song et al. | 2020 | [2010.02502v4](https://arxiv.org/abs/2010.02502v4) | 22
**DDPM**. Denoising Diffusion Probabilistic Models | Ho et al. | 2020 | [2006.11239v2](https://arxiv.org/abs/2006.11239v2) | 25
**DeepCache**. DeepCache: Accelerating Diffusion Models for Free | Ma et al. | 2023 | [2312.00858v2](https://arxiv.org/abs/2312.00858v2) | 18
**DEFT**. DEFT: Decompositional Efficient Fine-Tuning for Text-to-Image Models | Kumar et al. | 2025 | [2509.22793v1](https://arxiv.org/abs/2509.22793v1) | 21
**DEIS**. Fast Sampling of Diffusion Models with Exponential Integrator | Zhang & Chen | 2022 | [2204.13902v4](https://arxiv.org/abs/2204.13902v4) | 33
**Denoising Diffusion Bridge**. Denoising Diffusion Bridge Models | Zhou et al. | 2023 | [2309.16948v3](https://arxiv.org/abs/2309.16948v3) | 26
**Diff-Pruning**. Structural Pruning for Diffusion Models | Fang et al. | 2023 | [2305.10924v3](https://arxiv.org/abs/2305.10924v3) | 13
**DiffEdit**. DiffEdit: Diffusion-based semantic image editing with mask guidance | Couairon et al. | 2022 | [2210.11427v1](https://arxiv.org/abs/2210.11427v1) | 21
**DiffiT**. DiffiT: Diffusion Vision Transformers for Image Generation | Hatamizadeh et al. | 2023 | [2312.02139v3](https://arxiv.org/abs/2312.02139v3) | 31
**Diffusion Acceleration**. Understanding Diffusion Acceleration: Methods, Trade-Offs, and Open Questions | Mao et al. | 2026 | [2611.34056v1](https://arxiv.org/abs/2611.34056v1) | 21
**Diffusion Alignment**. Alignment of Diffusion Models: Fundamentals, Challenges, and Future | Liu et al. | 2024 | [2409.07253v4](https://arxiv.org/abs/2409.07253v4) | 35
**Diffusion DPO**. Diffusion Model Alignment Using Direct Preference Optimization | Wallace et al. | 2023 | [2311.12908v1](https://arxiv.org/abs/2311.12908v1) | 25
**Diffusion in Vision**. Diffusion Models in Vision: A Survey | Croitoru et al. | 2022 | [2209.04747v6](https://arxiv.org/abs/2209.04747v6) | 25
**Diffusion LoRA Ranks**. Understanding LoRA Rank Trade-offs in Diffusion Model Fine-Tuning | Khazrak et al. | 2026 | [2609.10656v1](https://arxiv.org/abs/2609.10656v1) | 13
**Diffusion Optimizers**. Optimizers for Diffusion Models: A Controlled Benchmark | Bolatov et al. | 2026 | [2609.23055v1](https://arxiv.org/abs/2609.23055v1) | 25
**Diffusion Probabilistic Models**. Deep Unsupervised Learning using Nonequilibrium Thermodynamics | Sohl-Dickstein et al. | 2015 | [1503.03585v8](https://arxiv.org/abs/1503.03585v8) | 18
**Diffusion State Spaces**. Scalable Diffusion Models with State Space Backbone | Fei et al. | 2024 | [2402.05608v3](https://arxiv.org/abs/2402.05608v3) | 17
**Diffusion Survey**. Diffusion Models: A Comprehensive Survey of Methods and Applications | Yang et al. | 2022 | [2209.00796v15](https://arxiv.org/abs/2209.00796v15) | 59
**Diffusion-RWKV**. Diffusion-RWKV: Scaling RWKV-Like Architectures for Diffusion Models | Fei et al. | 2024 | [2404.04478v1](https://arxiv.org/abs/2404.04478v1) | 12
**DiffusionCLIP**. DiffusionCLIP: Text-Guided Diffusion Models for Robust Image Manipulation | Kim et al. | 2021 | [2110.02711v6](https://arxiv.org/abs/2110.02711v6) | 28
**DiffusionNFT**. DiffusionNFT: Online Diffusion Reinforcement with Forward Process | Zheng et al. | 2025 | [2509.16117v2](https://arxiv.org/abs/2509.16117v2) | 22
**DiG**. DiG: Scalable and Efficient Diffusion Models with Gated Linear Attention | Zhu et al. | 2024 | [2405.18428v2](https://arxiv.org/abs/2405.18428v2) | 18
**DiM**. DiM: Diffusion Mamba for Efficient High-Resolution Image Synthesis | Teng et al. | 2024 | [2405.14224v2](https://arxiv.org/abs/2405.14224v2) | 17
**Dimba**. Dimba: Transformer-Mamba Diffusion Models | Fei et al. | 2024 | [2406.01159v1](https://arxiv.org/abs/2406.01159v1) | 15
**DistriFusion**. DistriFusion: Distributed Parallel Inference for High-Resolution Diffusion Models | Li et al. | 2024 | [2402.19481v4](https://arxiv.org/abs/2402.19481v4) | 12
**DiT**. Scalable Diffusion Models with Transformers | Peebles & Xie | 2022 | [2212.09748v2](https://arxiv.org/abs/2212.09748v2) | 25
**DiT Muon**. Scaling Muon for Diffusion Transformers | Li et al. | 2026 | [2608.20818v3](https://arxiv.org/abs/2608.20818v3) | 29
**DiT Token Caching**. Token Caching for Diffusion Transformer Acceleration | Lou et al. | 2024 | [2409.18523v2](https://arxiv.org/abs/2409.18523v2) | 15
**DMD**. One-step Diffusion with Distribution Matching Distillation | Yin et al. | 2023 | [2311.18828v4](https://arxiv.org/abs/2311.18828v4) | 22
**DMD2**. Improved Distribution Matching Distillation for Fast Image Synthesis | Yin et al. | 2024 | [2405.14867v2](https://arxiv.org/abs/2405.14867v2) | 26
**DPM-Solver**. DPM-Solver: A Fast ODE Solver for Diffusion Probabilistic Model Sampling in Around 10 Steps | Lu et al. | 2022 | [2206.00927v3](https://arxiv.org/abs/2206.00927v3) | 31
**DPM-Solver++**. DPM-Solver++: Fast Solver for Guided Sampling of Diffusion Probabilistic Models | Lu et al. | 2022 | [2211.01095v3](https://arxiv.org/abs/2211.01095v3) | 24
**DPM-Solver-v3**. DPM-Solver-v3: Improved Diffusion ODE Solver with Empirical Model Statistics | Zheng et al. | 2023 | [2310.13268v3](https://arxiv.org/abs/2310.13268v3) | 41
**DreamBooth**. DreamBooth: Fine Tuning Text-to-Image Diffusion Models for Subject-Driven Generation | Ruiz et al. | 2022 | [2208.12242v2](https://arxiv.org/abs/2208.12242v2) | 25
**DreamFusion**. DreamFusion: Text-to-3D using 2D Diffusion | Poole et al. | 2022 | [2209.14988v1](https://arxiv.org/abs/2209.14988v1) | 18
**DSV**. DSV: Exploiting Dynamic Sparsity to Accelerate Large-Scale Video DiT Training | Tan et al. | 2025 | [2502.07590v3](https://arxiv.org/abs/2502.07590v3) | 14
**EC-DiT**. EC-DIT: Scaling Diffusion Transformers with Adaptive Expert-Choice Routing | Sun et al. | 2024 | [2410.02098v5](https://arxiv.org/abs/2410.02098v5) | 19
**EDM**. Elucidating the Design Space of Diffusion-Based Generative Models | Karras et al. | 2022 | [2206.00364v2](https://arxiv.org/abs/2206.00364v2) | 47
**EDM2**. Analyzing and Improving the Training Dynamics of Diffusion Models | Karras et al. | 2023 | [2312.02696v2](https://arxiv.org/abs/2312.02696v2) | 39
**Elastic DiT**. Elastic Diffusion Transformer | Wang et al. | 2026 | [2602.13993v1](https://arxiv.org/abs/2602.13993v1) | 12
**Faster Diffusion**. Faster Diffusion: Rethinking the Role of the Encoder for Diffusion Model Inference | Li et al. | 2023 | [2312.09608v2](https://arxiv.org/abs/2312.09608v2) | 37
**FasterDiT**. FasterDiT: Towards Faster Diffusion Transformers Training without Architecture Modification | Yao et al. | 2024 | [2410.10356v2](https://arxiv.org/abs/2410.10356v2) | 17
**Flash Diffusion**. Flash Diffusion: Accelerating Any Conditional Diffusion Model for Few Steps Image Generation | Chadebec et al. | 2024 | [2406.02347v3](https://arxiv.org/abs/2406.02347v3) | 25
**Flow Matching**. Flow Matching for Generative Modeling | Lipman et al. | 2022 | [2210.02747v2](https://arxiv.org/abs/2210.02747v2) | 28
**Flow Optimizers**. Optimization Benchmark for Diffusion Models on Dynamical Systems | Schaipp | 2025 | [2510.19376v1](https://arxiv.org/abs/2510.19376v1) | 19
**Flow-GRPO**. Flow-GRPO: Training Flow Matching Models via Online RL | Liu et al. | 2025 | [2505.05470v5](https://arxiv.org/abs/2505.05470v5) | 29
**FLUX.1 Kontext**. FLUX.1 Kontext: Flow Matching for In-Context Image Generation and Editing in Latent Space | Labs et al. | 2025 | [2506.15742v2](https://arxiv.org/abs/2506.15742v2) | 19
**FORA**. FORA: Fast-Forward Caching in Diffusion Transformer Acceleration | Selvaraju et al. | 2024 | [2407.01425v1](https://arxiv.org/abs/2407.01425v1) | 11
**FourTune**. FourTune: Towards Fully 4-Bit Efficient Post-Training for Diffusion Models | Xue et al. | 2026 | [2607.05711v1](https://arxiv.org/abs/2607.05711v1) | 13
**FreeU**. FreeU: Free Lunch in Diffusion U-Net | Si et al. | 2023 | [2309.11497v2](https://arxiv.org/abs/2309.11497v2) | 12
**Generalized Consistency Trajectory Models**. Generalized Consistency Trajectory Models for Image Manipulation | Kim et al. | 2024 | [2403.12510v4](https://arxiv.org/abs/2403.12510v4) | 21
**GenEval**. GenEval: An Object-Focused Framework for Evaluating Text-to-Image Alignment | Ghosh et al. | 2023 | [2310.11513v1](https://arxiv.org/abs/2310.11513v1) | 21
**GLIDE**. GLIDE: Towards Photorealistic Image Generation and Editing with Text-Guided Diffusion Models | Nichol et al. | 2021 | [2112.10741v3](https://arxiv.org/abs/2112.10741v3) | 20
**GLIGEN**. GLIGEN: Open-Set Grounded Text-to-Image Generation | Li et al. | 2023 | [2301.07093v2](https://arxiv.org/abs/2301.07093v2) | 21
**Guided Diffusion Distillation**. On Distillation of Guided Diffusion Models | Meng et al. | 2022 | [2210.03142v3](https://arxiv.org/abs/2210.03142v3) | 36
**Half-Order Fine-Tuning**. Half-order Fine-Tuning for Diffusion Model: A Recursive Likelihood Ratio Optimizer | Ren et al. | 2025 | [2502.00639v3](https://arxiv.org/abs/2502.00639v3) | 27
**Human Motion Diffusion**. Human Motion Diffusion Model | Tevet et al. | 2022 | [2209.14916v2](https://arxiv.org/abs/2209.14916v2) | 12
**Hunyuan-DiT**. Hunyuan-DiT: A Powerful Multi-Resolution Diffusion Transformer with Fine-Grained Chinese Understanding | Li et al. | 2024 | [2405.08748v1](https://arxiv.org/abs/2405.08748v1) | 25
**ILVR**. ILVR: Conditioning Method for Denoising Diffusion Probabilistic Models | Choi et al. | 2021 | [2108.02938v2](https://arxiv.org/abs/2108.02938v2) | 14
**Imagen**. Photorealistic Text-to-Image Diffusion Models with Deep Language Understanding | Saharia et al. | 2022 | [2205.11487v1](https://arxiv.org/abs/2205.11487v1) | 46
**Imagen 3**. Imagen 3 | Imagen-Team-Google et al. | 2024 | [2408.07009v3](https://arxiv.org/abs/2408.07009v3) | 35
**Imagic**. Imagic: Text-Based Real Image Editing with Diffusion Models | Kawar et al. | 2022 | [2210.09276v3](https://arxiv.org/abs/2210.09276v3) | 16
**Improved DDPM**. Improved Denoising Diffusion Probabilistic Models | Nichol & Dhariwal | 2021 | [2102.09672v1](https://arxiv.org/abs/2102.09672v1) | 17
**Improved Noise Schedule**. Improved Noise Schedule for Diffusion Training | Hang et al. | 2024 | [2407.03297v2](https://arxiv.org/abs/2407.03297v2) | 20
**In-Context Edit**. In-Context Edit: Enabling Instructional Image Editing with In-Context Generation in Large Scale Diffusion Transformer | Zhang et al. | 2025 | [2504.20690v3](https://arxiv.org/abs/2504.20690v3) | 25
**Information-Guided Noise Scheduling**. Noise Scheduling as Information-Guided Allocation in Diffusion Training | Raya et al. | 2026 | [2602.18647v2](https://arxiv.org/abs/2602.18647v2) | 27
**InstaFlow**. InstaFlow: One Step is Enough for High-Quality Diffusion-Based Text-to-Image Generation | Liu et al. | 2023 | [2309.06380v2](https://arxiv.org/abs/2309.06380v2) | 30
**InstantCharacter**. InstantCharacter: Personalize Any Characters with a Scalable Diffusion Transformer Framework | Tao et al. | 2025 | [2504.12395v1](https://arxiv.org/abs/2504.12395v1) | 9
**InstructPix2Pix**. InstructPix2Pix: Learning to Follow Image Editing Instructions | Brooks et al. | 2022 | [2211.09800v2](https://arxiv.org/abs/2211.09800v2) | 15
**IntLoRA**. IntLoRA: Integral Low-rank Adaptation of Quantized Diffusion Models | Guo et al. | 2024 | [2410.21759v3](https://arxiv.org/abs/2410.21759v3) | 22
**IP-Adapter**. IP-Adapter: Text Compatible Image Prompt Adapter for Text-to-Image Diffusion Models | Ye et al. | 2023 | [2308.06721v1](https://arxiv.org/abs/2308.06721v1) | 16
**JiT**. Back to Basics: Let Denoising Generative Models Denoise | Li & He | 2025 | [2511.13720v2](https://arxiv.org/abs/2511.13720v2) | 18
**JiT Alignment**. Representation Alignment for Just Image Transformers is not Easier than You Think | Shin et al. | 2026 | [2603.14366v1](https://arxiv.org/abs/2603.14366v1) | 24
**KNN-Diffusion**. KNN-Diffusion: Image Generation via Large-Scale Retrieval | Sheynin et al. | 2022 | [2204.02849v2](https://arxiv.org/abs/2204.02849v2) | 26
**KOALA**. KOALA: Empirical Lessons Toward Memory-Efficient and Fast Diffusion Models for Text-to-Image Synthesis | Lee et al. | 2023 | [2312.04005v3](https://arxiv.org/abs/2312.04005v3) | 37
**LADD**. Fast High-Resolution Image Synthesis with Latent Adversarial Diffusion Distillation | Sauer et al. | 2024 | [2403.12015v1](https://arxiv.org/abs/2403.12015v1) | 19
**LAPTOP-Diff**. LAPTOP-Diff: Layer Pruning and Normalized Distillation for Compressing Diffusion Models | Zhang et al. | 2024 | [2404.11098v4](https://arxiv.org/abs/2404.11098v4) | 12
**LCM**. Latent Consistency Models: Synthesizing High-Resolution Images with Few-Step Inference | Luo et al. | 2023 | [2310.04378v1](https://arxiv.org/abs/2310.04378v1) | 18
**LCM-LoRA**. LCM-LoRA: A Universal Stable-Diffusion Acceleration Module | Luo et al. | 2023 | [2311.05556v1](https://arxiv.org/abs/2311.05556v1) | 7
**LDM**. High-Resolution Image Synthesis with Latent Diffusion Models | Rombach et al. | 2021 | [2112.10752v2](https://arxiv.org/abs/2112.10752v2) | 45
**Learning-to-Cache**. Learning-to-Cache: Accelerating Diffusion Transformer via Layer Caching | Ma et al. | 2024 | [2406.01733v2](https://arxiv.org/abs/2406.01733v2) | 23
**Lumina-T2X**. Lumina-T2X: Transforming Text into Any Modality, Resolution, and Duration via Flow-based Large Diffusion Transformers | Gao et al. | 2024 | [2405.05945v3](https://arxiv.org/abs/2405.05945v3) | 39
**Make-A-Video**. Make-A-Video: Text-to-Video Generation without Text-Video Data | Singer et al. | 2022 | [2209.14792v1](https://arxiv.org/abs/2209.14792v1) | 13
**MeanFlow**. Mean Flows for One-step Generative Modeling | Geng et al. | 2025 | [2505.13447v1](https://arxiv.org/abs/2505.13447v1) | 16
**Min-SNR**. Efficient Diffusion Training via Min-SNR Weighting Strategy | Hang et al. | 2023 | [2303.09556v3](https://arxiv.org/abs/2303.09556v3) | 18
**Mix-Opt**. Mix-Opt: Mixed Optimization for Memory-Efficient Personalization of Text-to-Image Diffusion Models | Choi et al. | 2025 | [2507.10029v3](https://arxiv.org/abs/2507.10029v3) | 17
**MixDQ**. MixDQ: Memory-Efficient Few-Step Text-to-Image Diffusion Models with Metric-Decoupled Mixed Precision Quantization | Zhao et al. | 2024 | [2405.17873v2](https://arxiv.org/abs/2405.17873v2) | 29
**Motion Planning Diffusion**. Motion Planning Diffusion: Learning and Planning of Robot Motions with Diffusion Models | Carvalho et al. | 2023 | [2308.01557v2](https://arxiv.org/abs/2308.01557v2) | 9
**MotionDiffuser**. MotionDiffuser: Controllable Multi-Agent Motion Prediction using Diffusion | Jiang et al. | 2023 | [2306.03083v1](https://arxiv.org/abs/2306.03083v1) | 14
**NCSN**. Generative Modeling by Estimating Gradients of the Data Distribution | Song & Ermon | 2019 | [1907.05600v3](https://arxiv.org/abs/1907.05600v3) | 23
**NCSNv2**. Improved Techniques for Training Score-Based Generative Models | Song & Ermon | 2020 | [2006.09011v2](https://arxiv.org/abs/2006.09011v2) | 31
**Neural Diffusion Models**. Neural Diffusion Models | Bartosh et al. | 2023 | [2310.08337v3](https://arxiv.org/abs/2310.08337v3) | 23
**Neural Flow Diffusion**. Neural Flow Diffusion Models: Learnable Forward Process for Improved Diffusion Modelling | Bartosh et al. | 2024 | [2404.12940v3](https://arxiv.org/abs/2404.12940v3) | 34
**Noise Schedules**. Common Diffusion Noise Schedules and Sample Steps are Flawed | Lin et al. | 2023 | [2305.08891v4](https://arxiv.org/abs/2305.08891v4) | 8
**Noise Scheduling**. On the Importance of Noise Scheduling for Diffusion Models | Chen | 2023 | [2301.10972v4](https://arxiv.org/abs/2301.10972v4) | 12
**Null-text Inversion**. Null-text Inversion for Editing Real Images using Guided Diffusion Models | Mokady et al. | 2022 | [2211.09794v1](https://arxiv.org/abs/2211.09794v1) | 20
**OmniGen2**. OmniGen2: Towards Instruction-Aligned Multimodal Generation | Wu et al. | 2025 | [2506.18871v4](https://arxiv.org/abs/2506.18871v4) | 24
**One More Step**. One More Step: A Versatile Plug-and-Play Module for Rectifying Diffusion Schedule Flaws and Enhancing Low-Frequency Controls | Hu et al. | 2023 | [2311.15744v1](https://arxiv.org/abs/2311.15744v1) | 21
**Ortho-Hydra**. Ortho-Hydra: Orthogonalized Experts for DiT LoRA | Ji | 2026 | [2605.03252v1](https://arxiv.org/abs/2605.03252v1) | 8
**Palette**. Palette: Image-to-Image Diffusion Models | Saharia et al. | 2021 | [2111.05826v2](https://arxiv.org/abs/2111.05826v2) | 29
**PipeFusion**. PipeFusion: Patch-level Pipeline Parallelism for Diffusion Transformers Inference | Fang et al. | 2024 | [2405.14430v4](https://arxiv.org/abs/2405.14430v4) | 22
**PixArt-α**. PixArt-α: Fast Training of Diffusion Transformer for Photorealistic Text-to-Image Synthesis | Chen et al. | 2023 | [2310.00426v3](https://arxiv.org/abs/2310.00426v3) | 31
**PixArt-Σ**. PixArt-Σ: Weak-to-Strong Training of Diffusion Transformer for 4K Text-to-Image Generation | Chen et al. | 2024 | [2403.04692v2](https://arxiv.org/abs/2403.04692v2) | 30
**PNDM**. Pseudo Numerical Methods for Diffusion Models on Manifolds | Liu et al. | 2022 | [2202.09778v2](https://arxiv.org/abs/2202.09778v2) | 24
**Progressive Distillation**. Progressive Distillation for Fast Sampling of Diffusion Models | Salimans & Ho | 2022 | [2202.00512v2](https://arxiv.org/abs/2202.00512v2) | 21
**Prompt-to-Prompt**. Prompt-to-Prompt Image Editing with Cross Attention Control | Hertz et al. | 2022 | [2208.01626v1](https://arxiv.org/abs/2208.01626v1) | 19
**PTQ for Diffusion**. Post-training Quantization on Diffusion Models | Shang et al. | 2022 | [2211.15736v3](https://arxiv.org/abs/2211.15736v3) | 11
**PTQ4DiT**. PTQ4DiT: Post-training Quantization for Diffusion Transformers | Wu et al. | 2024 | [2405.16005v3](https://arxiv.org/abs/2405.16005v3) | 18
**Q-DiT**. Q-DiT: Accurate Post-Training Quantization for Diffusion Transformers | Chen et al. | 2024 | [2406.17343v2](https://arxiv.org/abs/2406.17343v2) | 10
**Quantized Diffusion Tuning**. Memory-Efficient Fine-Tuning for Quantized Diffusion Model | Ryu et al. | 2024 | [2401.04339v2](https://arxiv.org/abs/2401.04339v2) | 30
**Qwen-Image**. Qwen-Image Technical Report | Wu et al. | 2025 | [2508.02324v1](https://arxiv.org/abs/2508.02324v1) | 46
**RAE**. Diffusion Transformers with Representation Autoencoders | Zheng et al. | 2025 | [2510.11690v1](https://arxiv.org/abs/2510.11690v1) | 31
**RAE Baselines**. Improved Baselines with Representation Autoencoders | Singh et al. | 2026 | [2605.18324v2](https://arxiv.org/abs/2605.18324v2) | 34
**Rectified Diffusion**. Rectified Diffusion: Straightness Is Not Your Need in Rectified Flow | Wang et al. | 2024 | [2410.07303v2](https://arxiv.org/abs/2410.07303v2) | 20
**Rectified Flow**. Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow | Liu et al. | 2022 | [2209.03003v1](https://arxiv.org/abs/2209.03003v1) | 41
**RenderDiffusion**. RenderDiffusion: Image Diffusion for 3D Reconstruction, Inpainting and Generation | Anciukevičius et al. | 2022 | [2211.09869v4](https://arxiv.org/abs/2211.09869v4) | 15
**REPA**. Representation Alignment for Generation: Training Diffusion Transformers Is Easier Than You Think | Yu et al. | 2024 | [2410.06940v4](https://arxiv.org/abs/2410.06940v4) | 43
**REPA-E**. REPA-E: Unlocking VAE for End-to-End Tuning with Latent Diffusion Transformers | Leng et al. | 2025 | [2504.10483v3](https://arxiv.org/abs/2504.10483v3) | 14
**RePaint**. RePaint: Inpainting using Denoising Diffusion Probabilistic Models | Lugmayr et al. | 2022 | [2201.09865v4](https://arxiv.org/abs/2201.09865v4) | 25
**RouteREPA**. RouteREPA: Routed Representation Alignment for Just Image Transformers | Tan et al. | 2026 | [2611.02941v1](https://arxiv.org/abs/2611.02941v1) | 23
**SA-Solver**. SA-Solver: Stochastic Adams Solver for Fast Sampling of Diffusion Models | Xue et al. | 2023 | [2309.05019v3](https://arxiv.org/abs/2309.05019v3) | 43
**Sana**. SANA: Efficient High-Resolution Image Synthesis with Linear Diffusion Transformers | Xie et al. | 2024 | [2410.10629v3](https://arxiv.org/abs/2410.10629v3) | 23
**SaRA**. SaRA: High-Efficient Diffusion Model Fine-tuning with Progressive Sparse Low-Rank Adaptation | Hu et al. | 2024 | [2409.06633v2](https://arxiv.org/abs/2409.06633v2) | 30
**Score SDE**. Score-Based Generative Modeling through Stochastic Differential Equations | Song et al. | 2020 | [2011.13456v2](https://arxiv.org/abs/2011.13456v2) | 36
**Score SDE Likelihood**. Maximum Likelihood Training of Score-Based Diffusion Models | Song et al. | 2021 | [2101.09258v4](https://arxiv.org/abs/2101.09258v4) | 24
**SCott**. SCott: Accelerating Diffusion Models with Stochastic Consistency Distillation | Liu et al. | 2024 | [2403.01505v4](https://arxiv.org/abs/2403.01505v4) | 23
**SD-DiT**. SD-DiT: Unleashing the Power of Self-supervised Discrimination in Diffusion Transformer | Zhu et al. | 2024 | [2403.17004v1](https://arxiv.org/abs/2403.17004v1) | 13
**SDEdit**. SDEdit: Guided Image Synthesis and Editing with Stochastic Differential Equations | Meng et al. | 2021 | [2108.01073v2](https://arxiv.org/abs/2108.01073v2) | 33
**SDXL**. SDXL: Improving Latent Diffusion Models for High-Resolution Image Synthesis | Podell et al. | 2023 | [2307.01952v1](https://arxiv.org/abs/2307.01952v1) | 21
**SDXL Distillation**. Progressive Knowledge Distillation Of Stable Diffusion XL Using Layer Level Loss | Gupta et al. | 2024 | [2401.02677v1](https://arxiv.org/abs/2401.02677v1) | 9
**SDXL-Lightning**. SDXL-Lightning: Progressive Adversarial Diffusion Distillation | Lin et al. | 2024 | [2402.13929v3](https://arxiv.org/abs/2402.13929v3) | 13
**Semantic Image Synthesis**. Semantic Image Synthesis via Diffusion Models | Zhou et al. | 2022 | [2207.00050v4](https://arxiv.org/abs/2207.00050v4) | 12
**Shortcut Models**. One Step Diffusion via Shortcut Models | Frans et al. | 2024 | [2410.12557v3](https://arxiv.org/abs/2410.12557v3) | 17
**SiD**. Few-Step Diffusion via Score identity Distillation | Zhou et al. | 2025 | [2505.12674v1](https://arxiv.org/abs/2505.12674v1) | 33
**SiT**. SiT: Exploring Flow and Diffusion-based Generative Models with Scalable Interpolant Transformers | Ma et al. | 2024 | [2401.08740v2](https://arxiv.org/abs/2401.08740v2) | 35
**SlimFlow**. SlimFlow: Training Smaller One-Step Diffusion Models with Rectified Flow | Zhu et al. | 2024 | [2407.12718v2](https://arxiv.org/abs/2407.12718v2) | 24
**SnapFusion**. SnapFusion: Text-to-Image Diffusion Model on Mobile Devices within Two Seconds | Li et al. | 2023 | [2306.00980v3](https://arxiv.org/abs/2306.00980v3) | 17
**SR3**. Image Super-Resolution via Iterative Refinement | Saharia et al. | 2021 | [2104.07636v2](https://arxiv.org/abs/2104.07636v2) | 28
**Stable Diffusion 3**. Scaling Rectified Flow Transformers for High-Resolution Image Synthesis | Esser et al. | 2024 | [2403.03206v1](https://arxiv.org/abs/2403.03206v1) | 28
**Stable Video Diffusion**. Stable Video Diffusion: Scaling Latent Video Diffusion Models to Large Datasets | Blattmann et al. | 2023 | [2311.15127v1](https://arxiv.org/abs/2311.15127v1) | 30
**SVDiff**. SVDiff: Compact Parameter Space for Diffusion Fine-Tuning | Han et al. | 2023 | [2303.11305v4](https://arxiv.org/abs/2303.11305v4) | 22
**Textual Inversion**. An Image is Worth One Word: Personalizing Text-to-Image Generation using Textual Inversion | Gal et al. | 2022 | [2208.01618v1](https://arxiv.org/abs/2208.01618v1) | 26
**TimeStep Master**. TimeStep Master: Asymmetrical Mixture of Timestep LoRA Experts for Versatile and Efficient Diffusion Models in Vision | Zhuang et al. | 2025 | [2503.07416v1](https://arxiv.org/abs/2503.07416v1) | 17
**ToMeSD**. Token Merging for Fast Stable Diffusion | Bolya & Hoffman | 2023 | [2303.17604v1](https://arxiv.org/abs/2303.17604v1) | 6
**Tune-A-Video**. Tune-A-Video: One-Shot Tuning of Image Diffusion Models for Text-to-Video Generation | Wu et al. | 2022 | [2212.11565v2](https://arxiv.org/abs/2212.11565v2) | 16
**U-DiT**. U-DiTs: Downsample Tokens in U-Shaped Diffusion Transformers | Tian et al. | 2024 | [2405.02730v3](https://arxiv.org/abs/2405.02730v3) | 20
**U-ViT**. All are Worth Words: A ViT Backbone for Diffusion Models | Bao et al. | 2022 | [2209.12152v4](https://arxiv.org/abs/2209.12152v4) | 21
**UniPC**. UniPC: A Unified Predictor-Corrector Framework for Fast Sampling of Diffusion Models | Zhao et al. | 2023 | [2302.04867v4](https://arxiv.org/abs/2302.04867v4) | 28
**UniTune**. UniTune: Text-Driven Image Editing by Fine Tuning a Diffusion Model on a Single Image | Valevski et al. | 2022 | [2210.09477v4](https://arxiv.org/abs/2210.09477v4) | 16
**Variational Diffusion**. Variational Diffusion Models | Kingma et al. | 2021 | [2107.00630v6](https://arxiv.org/abs/2107.00630v6) | 27
**Video Diffusion**. Video Diffusion Models | Ho et al. | 2022 | [2204.03458v2](https://arxiv.org/abs/2204.03458v2) | 15
**VQ4DiT**. VQ4DiT: Efficient Post-Training Vector Quantization for Diffusion Transformers | Deng et al. | 2024 | [2408.17131v1](https://arxiv.org/abs/2408.17131v1) | 11
**Wuerstchen**. Wuerstchen: An Efficient Architecture for Large-Scale Text-to-Image Diffusion Models | Pernias et al. | 2023 | [2306.00637v2](https://arxiv.org/abs/2306.00637v2) | 29
**ZigMa**. ZigMa: A DiT-style Zigzag Mamba Diffusion Model | Hu et al. | 2024 | [2403.13802v3](https://arxiv.org/abs/2403.13802v3) | 34
**Δ-DiT**. Δ-DiT: A Training-Free Acceleration Method Tailored for Diffusion Transformers | Chen et al. | 2024 | [2406.01125v1](https://arxiv.org/abs/2406.01125v1) | 12

## Внимание и длинный контекст

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**Adaptive Attention Span**. Adaptive Attention Span in Transformers | Sukhbaatar et al. | 2019 | [1905.07799v2](https://arxiv.org/abs/1905.07799v2) | 5
**AGaLiTe**. AGaLiTe: Approximate Gated Linear Transformers for Online Reinforcement Learning | Pramanik et al. | 2023 | [2310.15719v2](https://arxiv.org/abs/2310.15719v2) | 36
**Agent Attention**. Agent Attention: On the Integration of Softmax and Linear Attention | Han et al. | 2023 | [2312.08874v3](https://arxiv.org/abs/2312.08874v3) | 30
**ATLAS Memory**. ATLAS: Learning to Optimally Memorize the Context at Test Time | Behrouz et al. | 2025 | [2505.23735v1](https://arxiv.org/abs/2505.23735v1) | 31
**Attention Free Transformer**. An Attention Free Transformer | Zhai et al. | 2021 | [2105.14103v2](https://arxiv.org/abs/2105.14103v2) | 29
**Attention Residuals**. Attention Residuals | Team et al. | 2026 | [2603.15031v1](https://arxiv.org/abs/2603.15031v1) | 21
**Based LM**. Simple linear attention language models balance the recall-throughput tradeoff | Arora et al. | 2024 | [2402.18668v2](https://arxiv.org/abs/2402.18668v2) | 78
**Bilateral Log-Linear Attention**. Bilateral Log-Linear Attention | Islam & Cong | 2026 | [2611.18974v1](https://arxiv.org/abs/2611.18974v1) | 24
**Block-Recurrent Transformer**. Block-Recurrent Transformers | Hutchins et al. | 2022 | [2203.07852v3](https://arxiv.org/abs/2203.07852v3) | 25
**Blockwise Self-Attention**. Blockwise Self-Attention for Long Document Understanding | Qiu et al. | 2019 | [1911.02972v2](https://arxiv.org/abs/1911.02972v2) | 12
**Bounded Memory Attention**. ABC: Attention with Bounded-memory Control | Peng et al. | 2021 | [2110.02488v2](https://arxiv.org/abs/2110.02488v2) | 15
**Cached Transformers**. Cached Transformers: Improving Transformers with Differentiable Memory Cache | Zhang et al. | 2023 | [2312.12742v1](https://arxiv.org/abs/2312.12742v1) | 12
**Comba**. Comba: Improving Bilinear RNNs with Closed-loop Control | Hu et al. | 2025 | [2506.02475v5](https://arxiv.org/abs/2506.02475v5) | 27
**Compress and Attend**. Controllably Efficient Language Models | Prakash et al. | 2025 | [2511.05313v2](https://arxiv.org/abs/2511.05313v2) | 37
**Compressive Transformer**. Compressive Transformers for Long-Range Sequence Modelling | Rae et al. | 2019 | [1911.05507v1](https://arxiv.org/abs/1911.05507v1) | 19
**CoPE**. Contextual Position Encoding: Learning to Count What's Important | Golovneva et al. | 2024 | [2405.18719v2](https://arxiv.org/abs/2405.18719v2) | 17
**cosFormer**. cosFormer: Rethinking Softmax in Attention | Qin et al. | 2022 | [2202.08791v1](https://arxiv.org/abs/2202.08791v1) | 15
**Cross-Layer Attention**. Reducing Transformer Key-Value Cache Size with Cross-Layer Attention | Brandon et al. | 2024 | [2405.12981v1](https://arxiv.org/abs/2405.12981v1) | 16
**Cross-Layer Routing**. Rethinking Cross-Layer Information Routing in Diffusion Transformers | Xu et al. | 2026 | [2605.20708v4](https://arxiv.org/abs/2605.20708v4) | 18
**CyFA**. CyFA: Linear Sequence Modeling with Relative-Time-Partitioned Memory | Chen et al. | 2026 | [2609.36259v1](https://arxiv.org/abs/2609.36259v1) | 25
**Delta-Softmax Attention**. Delta-Softmax Attention: Unbounded Recall with Key-Selective Erasure and Constant-Memory Scaling | Guo et al. | 2026 | [2612.20844v2](https://arxiv.org/abs/2612.20844v2) | 26
**DeltaNet**. Parallelizing Linear Transformers with the Delta Rule over Sequence Length | Yang et al. | 2024 | [2406.06484v6](https://arxiv.org/abs/2406.06484v6) | 25
**DeltaProduct**. DeltaProduct: Improving State-Tracking in Linear RNNs via Householder Products | Siems et al. | 2025 | [2502.10297v7](https://arxiv.org/abs/2502.10297v7) | 39
**Differential Transformer**. Differential Transformer | Ye et al. | 2024 | [2410.05258v2](https://arxiv.org/abs/2410.05258v2) | 21
**Dual DeltaNet**. Dual DeltaNet: Value-Side Memory Reorganization for Linear Attention | Qian et al. | 2026 | [2610.38578v1](https://arxiv.org/abs/2610.38578v1) | 12
**Dynamic Short Convolutions**. Dynamic Short Convolutions Improve Transformers | Sieberling et al. | 2026 | [2606.03825v2](https://arxiv.org/abs/2606.03825v2) | 20
**Efficient Attention Vision**. Efficient Attention: Attention with Linear Complexities | Shen et al. | 2018 | [1812.01243v10](https://arxiv.org/abs/1812.01243v10) | 10
**Efficient Long-Range Transformers**. Efficient Long-Range Transformers: You Need to Attend More, but Not Necessarily at Every Layer | Zhang et al. | 2023 | [2310.12442v1](https://arxiv.org/abs/2310.12442v1) | 12
**Efficient Transformers Survey**. Efficient Transformers: A Survey | Tay et al. | 2020 | [2009.06732v3](https://arxiv.org/abs/2009.06732v3) | 39
**Engram**. Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models | Cheng et al. | 2026 | [2601.07372v2](https://arxiv.org/abs/2601.07372v2) | 35
**Fast Weight External Memory**. Fast Weight External Memory | Yuan et al. | 2026 | [2612.27029v1](https://arxiv.org/abs/2612.27029v1) | 26
**Fast Weight Programmers**. Linear Transformers Are Secretly Fast Weight Programmers | Schlag et al. | 2021 | [2102.11174v3](https://arxiv.org/abs/2102.11174v3) | 16
**Faster Transformers Survey**. A Practical Survey on Faster and Lighter Transformers | Fournier et al. | 2021 | [2103.14636v2](https://arxiv.org/abs/2103.14636v2) | 40
**FFN Memory**. Transformer Feed-Forward Layers Are Key-Value Memories | Geva et al. | 2020 | [2012.14913v2](https://arxiv.org/abs/2012.14913v2) | 12
**FLASH Transformer**. Transformer Quality in Linear Time | Hua et al. | 2022 | [2202.10447v2](https://arxiv.org/abs/2202.10447v2) | 19
**Flash-GDN2**. Flash-GDN2 (Part 1): Fast and Spectrally Bounded Gated DeltaNet-2 on Blackwell | Urumbekov | 2026 | [2612.14177v1](https://arxiv.org/abs/2612.14177v1) | 37
**FlashAttention-4**. FlashAttention-4: Algorithm and Kernel Pipelining Co-Design for Asymmetric Hardware Scaling | Zadouri et al. | 2026 | [2603.05451v1](https://arxiv.org/abs/2603.05451v1) | 20
**FNet**. FNet: Mixing Tokens with Fourier Transforms | Lee-Thorp et al. | 2021 | [2105.03824v4](https://arxiv.org/abs/2105.03824v4) | 18
**Forgetting Transformer**. Forgetting Transformer: Softmax Attention with a Forget Gate | Lin et al. | 2025 | [2503.02130v2](https://arxiv.org/abs/2503.02130v2) | 35
**Gated Attention for LLMs**. Gated Attention for Large Language Models: Non-linearity, Sparsity, and Attention-Sink-Free | Qiu et al. | 2025 | [2505.06708v1](https://arxiv.org/abs/2505.06708v1) | 17
**Gated DeltaNet**. Gated Delta Networks: Improving Mamba2 with Delta Rule | Yang et al. | 2024 | [2412.06464v3](https://arxiv.org/abs/2412.06464v3) | 22
**Gated DeltaNet-2**. Gated DeltaNet-2: Decoupling Erase and Write in Linear Attention | Hatamizadeh et al. | 2026 | [2605.22791v2](https://arxiv.org/abs/2605.22791v2) | 36
**Gated KalmaNet**. Gated KalmaNet: A Fading Memory Layer Through Test-Time Ridge Regression | Peng et al. | 2025 | [2511.21016v3](https://arxiv.org/abs/2511.21016v3) | 32
**Gated Slot Attention**. Gated Slot Attention for Efficient Linear-Time Sequence Modeling | Zhang et al. | 2024 | [2409.07146v2](https://arxiv.org/abs/2409.07146v2) | 23
**Gated Slot Attention-2**. Gated Slot Attention-2: Two-Sided Associative Memory Correction in Linear Attention | Li et al. | 2026 | [2610.02816v1](https://arxiv.org/abs/2610.02816v1) | 17
**GLA**. Gated Linear Attention Transformers with Hardware-Efficient Training | Yang et al. | 2023 | [2312.06635v6](https://arxiv.org/abs/2312.06635v6) | 23
**gMLP**. Pay Attention to MLPs | Liu et al. | 2021 | [2105.08050v2](https://arxiv.org/abs/2105.08050v2) | 15
**Griffin**. Griffin: Mixing Gated Linear Recurrences with Local Attention for Efficient Language Models | De et al. | 2024 | [2402.19427v1](https://arxiv.org/abs/2402.19427v1) | 25
**Grouped Value Attention**. Grouped Value Attention: Efficient KV Caching via On-Demand Key Reconstruction | Tripathi et al. | 2026 | [2609.13285v2](https://arxiv.org/abs/2609.13285v2) | 15
**Hedgehog**. The Hedgehog & the Porcupine: Expressive Linear Attentions with Softmax Mimicry | Zhang et al. | 2024 | [2402.04347v1](https://arxiv.org/abs/2402.04347v1) | 30
**HGRN**. Hierarchically Gated Recurrent Neural Network for Sequence Modeling | Qin et al. | 2023 | [2311.04823v1](https://arxiv.org/abs/2311.04823v1) | 20
**HGRN2**. HGRN2: Gated Linear RNNs with State Expansion | Qin et al. | 2024 | [2404.07904v2](https://arxiv.org/abs/2404.07904v2) | 18
**HiPPO**. HiPPO: Recurrent Memory with Optimal Polynomial Projections | Gu et al. | 2020 | [2008.07669v2](https://arxiv.org/abs/2008.07669v2) | 47
**HiPPO Training**. How to Train Your HiPPO: State Space Models with Generalized Orthogonal Basis Projections | Gu et al. | 2022 | [2206.12037v2](https://arxiv.org/abs/2206.12037v2) | 39
**Hybrid Layer Roles**. How Do Recurrent and Attention Layers Divide Labor in Hybrid Language Models? | Cheng et al. | 2026 | [2612.01267v2](https://arxiv.org/abs/2612.01267v2) | 20
**Hyper-Connections**. Hyper-Connections | Zhu et al. | 2024 | [2409.19606v3](https://arxiv.org/abs/2409.19606v3) | 37
**Integral DeltaNet**. Integral DeltaNet: Improved Linear Attention with Adaptive Memory Integration | Oh et al. | 2026 | [2611.32063v1](https://arxiv.org/abs/2611.32063v1) | 18
**Jamba**. Jamba: A Hybrid Transformer-Mamba Language Model | Lieber et al. | 2024 | [2403.19887v2](https://arxiv.org/abs/2403.19887v2) | 17
**Kalman Delta Networks**. Kalman Delta Networks: Uncertainty-aware Associative Memory | Bui et al. | 2026 | [2609.07816v3](https://arxiv.org/abs/2609.07816v3) | 30
**KERPLE**. KERPLE: Kernelized Relative Positional Embedding for Length Extrapolation | Chi et al. | 2022 | [2205.09921v2](https://arxiv.org/abs/2205.09921v2) | 21
**Kimi Linear**. Kimi Linear: An Expressive, Efficient Attention Architecture | Team et al. | 2025 | [2510.26692v2](https://arxiv.org/abs/2510.26692v2) | 28
**KV Head Compression**. Effectively Compress KV Heads for LLM | Yu et al. | 2024 | [2406.07056v1](https://arxiv.org/abs/2406.07056v1) | 14
**L-Eval**. L-Eval: Instituting Standardized Evaluation for Long Context Language Models | An et al. | 2023 | [2307.11088v3](https://arxiv.org/abs/2307.11088v3) | 26
**LambdaNetworks**. LambdaNetworks: Modeling Long-Range Interactions Without Attention | Bello | 2021 | [2102.08602v1](https://arxiv.org/abs/2102.08602v1) | 31
**Landmark Attention**. Landmark Attention: Random-Access Infinite Context Length for Transformers | Mohtashami & Jaggi | 2023 | [2305.16300v2](https://arxiv.org/abs/2305.16300v2) | 19
**Learnable Kernel Attention**. Linear Transformers with Learnable Kernel Functions are Better In-Context Models | Aksenov et al. | 2024 | [2402.10644v2](https://arxiv.org/abs/2402.10644v2) | 14
**Lightning Attention**. Various Lengths, Constant Speed: Efficient Language Modeling with Lightning Attention | Qin et al. | 2024 | [2405.17381v2](https://arxiv.org/abs/2405.17381v2) | 19
**Lightning Attention-2**. Lightning Attention-2: A Free Lunch for Handling Unlimited Sequence Lengths in Large Language Models | Qin et al. | 2024 | [2401.04658v2](https://arxiv.org/abs/2401.04658v2) | 11
**Linear Attention Architectures**. Linear Attention Architectures: Mechanisms, Trade-offs, and Cross-Layer Routing | Cerruti et al. | 2026 | [2607.07953v1](https://arxiv.org/abs/2607.07953v1) | 20
**Linear Attention Capacity**. Linear Attention Has Superlinear Capacity | Guo et al. | 2026 | [2612.03155v1](https://arxiv.org/abs/2612.03155v1) | 44
**Linear Recurrent Unit**. Resurrecting Recurrent Neural Networks for Long Sequences | Orvieto et al. | 2023 | [2303.06349v1](https://arxiv.org/abs/2303.06349v1) | 30
**Linear Scaling Laws**. Scaling Laws for Linear Complexity Language Models | Shen et al. | 2024 | [2406.16690v1](https://arxiv.org/abs/2406.16690v1) | 50
**Linear Transformer**. Transformers are RNNs: Fast Autoregressive Transformers with Linear Attention | Katharopoulos et al. | 2020 | [2006.16236v3](https://arxiv.org/abs/2006.16236v3) | 17
**Llamba**. Llamba: Scaling Distilled Recurrent Models for Efficient Language Processing | Bick et al. | 2025 | [2502.14458v2](https://arxiv.org/abs/2502.14458v2) | 13
**Log-Linear Attention**. Log-Linear Attention | Guo et al. | 2025 | [2506.04761v3](https://arxiv.org/abs/2506.04761v3) | 22
**Log-linear Sparse Attention**. Trainable Log-linear Sparse Attention for Efficient Diffusion Transformers | Zhou et al. | 2025 | [2512.16615v2](https://arxiv.org/abs/2512.16615v2) | 12
**LoLA**. LoLA: Low-Rank Linear Attention With Sparse Caching | McDermott et al. | 2025 | [2505.23666v3](https://arxiv.org/abs/2505.23666v3) | 29
**Long Context Scaling**. Effective Long-Context Scaling of Foundation Models | Xiong et al. | 2023 | [2309.16039v3](https://arxiv.org/abs/2309.16039v3) | 23
**Long Context Survey**. A Comprehensive Survey on Long Context Language Modeling | Liu et al. | 2025 | [2503.17407v2](https://arxiv.org/abs/2503.17407v2) | 133
**Long Text Survey**. A Survey on Long Text Modeling with Transformers | Dong et al. | 2023 | [2302.14502v2](https://arxiv.org/abs/2302.14502v2) | 11
**Long-Range Memory**. Do Transformers Need Deep Long-Range Memory | Rae & Razavi | 2020 | [2007.03356v1](https://arxiv.org/abs/2007.03356v1) | 6
**LongBench**. LongBench: A Bilingual, Multitask Benchmark for Long Context Understanding | Bai et al. | 2023 | [2308.14508v2](https://arxiv.org/abs/2308.14508v2) | 19
**LongCat ZigZag**. Efficient Context Scaling with LongCat ZigZag Attention | Zhang et al. | 2025 | [2512.23966v2](https://arxiv.org/abs/2512.23966v2) | 10
**Longhorn**. Longhorn: State Space Models are Amortized Online Learners | Liu et al. | 2024 | [2407.14207v5](https://arxiv.org/abs/2407.14207v5) | 14
**LongNet**. LongNet: Scaling Transformers to 1,000,000,000 Tokens | Ding et al. | 2023 | [2307.02486v2](https://arxiv.org/abs/2307.02486v2) | 15
**Looped Latent Attention**. Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers | Neill & Reid | 2026 | [2607.15456v2](https://arxiv.org/abs/2607.15456v2) | 21
**LRA Benchmark**. Long Range Arena: A Benchmark for Efficient Transformers | Tay et al. | 2020 | [2011.04006v1](https://arxiv.org/abs/2011.04006v1) | 16
**LSSL**. Combining Recurrent, Convolutional, and Continuous-time Models with Linear State-Space Layers | Gu et al. | 2021 | [2110.13985v1](https://arxiv.org/abs/2110.13985v1) | 46
**M1 Mamba**. M1: Towards Scalable Test-Time Compute with Mamba Reasoning Models | Wang et al. | 2025 | [2504.10449v3](https://arxiv.org/abs/2504.10449v3) | 15
**Mamba in the Llama**. The Mamba in the Llama: Distilling and Accelerating Hybrid Models | Wang et al. | 2024 | [2408.15237v4](https://arxiv.org/abs/2408.15237v4) | 19
**Mamba-3**. Mamba-3: Improved Sequence Modeling using State Space Principles | Lahoti et al. | 2026 | [2603.15569v1](https://arxiv.org/abs/2603.15569v1) | 31
**MEGA**. Mega: Moving Average Equipped Gated Attention | Ma et al. | 2022 | [2209.10655v3](https://arxiv.org/abs/2209.10655v3) | 26
**Megalodon**. Megalodon: Efficient LLM Pretraining and Inference with Unlimited Context Length | Ma et al. | 2024 | [2404.08801v2](https://arxiv.org/abs/2404.08801v2) | 18
**Memorizing Transformers**. Memorizing Transformers | Wu et al. | 2022 | [2203.08913v1](https://arxiv.org/abs/2203.08913v1) | 19
**Memory Attention**. Memory Attention | Kang | 2026 | [2609.28399v2](https://arxiv.org/abs/2609.28399v2) | 14
**Memory-Efficient Attention**. Self-attention Does Not Need \$O(n^2)\$ Memory | Rabe & Staats | 2021 | [2112.05682v3](https://arxiv.org/abs/2112.05682v3) | 8
**MesaNet**. MesaNet: Sequence Modeling by Locally Optimal Test-Time Training | Oswald et al. | 2025 | [2506.05233v2](https://arxiv.org/abs/2506.05233v2) | 53
**MetaLA**. MetaLA: Unified Optimal Linear Approximation to Softmax Attention Map | Chou et al. | 2024 | [2411.10741v1](https://arxiv.org/abs/2411.10741v1) | 34
**MInference**. MInference 1.0: Accelerating Pre-filling for Long-Context LLMs via Dynamic Sparse Attention | Jiang et al. | 2024 | [2407.02490v2](https://arxiv.org/abs/2407.02490v2) | 27
**minGRU**. Were RNNs All We Needed? | Feng et al. | 2024 | [2410.01201v3](https://arxiv.org/abs/2410.01201v3) | 27
**MiniMax Sparse Attention**. MiniMax Sparse Attention | Lai et al. | 2026 | [2606.13392v2](https://arxiv.org/abs/2606.13392v2) | 30
**MiniMax Sparse Attention 2**. MiniMax Sparse Attention 2: Hardware-Efficient Long-Context Modeling at Frontier Scale | Lai et al. | 2026 | [2612.07395v1](https://arxiv.org/abs/2612.07395v1) | 52
**MiniMax-01**. MiniMax-01: Scaling Foundation Models with Lightning Attention | MiniMax et al. | 2025 | [2501.08313v1](https://arxiv.org/abs/2501.08313v1) | 68
**Mixture of Attention Spans**. Mixture of Attention Spans: Optimizing LLM Inference Efficiency with Heterogeneous Sliding-Window Lengths | Fu et al. | 2024 | [2406.14909v3](https://arxiv.org/abs/2406.14909v3) | 33
**Mixture of Memories**. MoM: Linear Sequence Modeling with Mixture-of-Memories | Du et al. | 2025 | [2502.13685v4](https://arxiv.org/abs/2502.13685v4) | 18
**Mixture of Sparse Attention**. Mixture of Sparse Attention: Content-Based Learnable Sparse Attention via Expert-Choice Routing | Piękos et al. | 2025 | [2505.00315v1](https://arxiv.org/abs/2505.00315v1) | 23
**MoBA**. MoBA: Mixture of Block Attention for Long-Context LLMs | Lu et al. | 2025 | [2502.13189v1](https://arxiv.org/abs/2502.13189v1) | 15
**MoH**. MoH: Multi-Head Attention as Mixture-of-Head Attention | Jin et al. | 2024 | [2410.11842v3](https://arxiv.org/abs/2410.11842v3) | 23
**MonarchAttention**. MonarchAttention: Zero-Shot Conversion to Fast, Hardware-Aware Structured Attention | Yaras et al. | 2025 | [2505.18698v2](https://arxiv.org/abs/2505.18698v2) | 22
**MoSKA**. MoSKA: Mixture of Shared KV Attention for Efficient Long-Sequence LLM Inference | Rhee et al. | 2025 | [2511.06010v1](https://arxiv.org/abs/2511.06010v1) | 4
**Multi-Head Specialization**. Analyzing Multi-Head Self-Attention: Specialized Heads Do the Heavy Lifting, the Rest Can Be Pruned | Voita et al. | 2019 | [1905.09418v2](https://arxiv.org/abs/1905.09418v2) | 12
**Multi-State RNNs**. Transformers are Multi-State RNNs | Oren et al. | 2024 | [2401.06104v2](https://arxiv.org/abs/2401.06104v2) | 18
**Native Sparse Attention**. Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention | Yuan et al. | 2025 | [2502.11089v2](https://arxiv.org/abs/2502.11089v2) | 25
**NoPE**. Length Generalization of Causal Transformers without Position Encoding | Wang et al. | 2024 | [2404.12224v2](https://arxiv.org/abs/2404.12224v2) | 17
**Nyströmformer**. Nyströmformer: A Nyström-Based Algorithm for Approximating Self-Attention | Xiong et al. | 2021 | [2102.03902v3](https://arxiv.org/abs/2102.03902v3) | 10
**Parallax**. Parallax: Parameterized Local Linear Attention for Language Modeling | Zuo et al. | 2026 | [2605.29157v1](https://arxiv.org/abs/2605.29157v1) | 33
**PaTH Attention**. PaTH Attention: Position Encoding via Accumulating Householder Transformations | Yang et al. | 2025 | [2505.16381v2](https://arxiv.org/abs/2505.16381v2) | 21
**Persistent Memory**. Augmenting Self-attention with Persistent Memory | Sukhbaatar et al. | 2019 | [1907.01470v1](https://arxiv.org/abs/1907.01470v1) | 11
**PoSE**. PoSE: Efficient Context Window Extension of LLMs via Positional Skip-wise Training | Zhu et al. | 2023 | [2309.10400v3](https://arxiv.org/abs/2309.10400v3) | 15
**Position Encoding Generalization**. The Impact of Positional Encoding on Length Generalization in Transformers | Kazemnejad et al. | 2023 | [2305.19466v2](https://arxiv.org/abs/2305.19466v2) | 37
**Preconditioned DeltaNet**. Preconditioned DeltaNet: Curvature-aware Sequence Modeling for Linear Recurrences | Tumma et al. | 2026 | [2604.21100v1](https://arxiv.org/abs/2604.21100v1) | 40
**Primer**. Primer: Searching for Efficient Transformers for Language Modeling | So et al. | 2021 | [2109.08668v2](https://arxiv.org/abs/2109.08668v2) | 34
**Quest Attention**. Quest: Query-Aware Sparsity for Efficient Long-Context LLM Inference | Tang et al. | 2024 | [2406.10774v2](https://arxiv.org/abs/2406.10774v2) | 11
**Qwen2.5-1M**. Qwen2.5-1M Technical Report | Yang et al. | 2025 | [2501.15383v1](https://arxiv.org/abs/2501.15383v1) | 19
**QwenLong-L1**. QwenLong-L1: Towards Long-Context Large Reasoning Models with Reinforcement Learning | Wan et al. | 2025 | [2505.17667v2](https://arxiv.org/abs/2505.17667v2) | 23
**Random Feature Attention**. Random Feature Attention | Peng et al. | 2021 | [2103.02143v2](https://arxiv.org/abs/2103.02143v2) | 19
**Recurrent Fast Weights**. Going Beyond Linear Transformers with Recurrent Fast Weight Programmers | Irie et al. | 2021 | [2106.06295v2](https://arxiv.org/abs/2106.06295v2) | 25
**RecurrentGemma**. RecurrentGemma: Moving Past Transformers for Efficient Open Language Models | Botev et al. | 2024 | [2404.07839v2](https://arxiv.org/abs/2404.07839v2) | 5
**ReGLA**. ReGLA: Refining Gated Linear Attention | Lu et al. | 2025 | [2502.01578v3](https://arxiv.org/abs/2502.01578v3) | 15
**Relative Position Embeddings**. Improve Transformer Models with Better Relative Position Embeddings | Huang et al. | 2020 | [2009.13658v1](https://arxiv.org/abs/2009.13658v1) | 9
**Relative Position Representations**. Self-Attention with Relative Position Representations | Shaw et al. | 2018 | [1803.02155v2](https://arxiv.org/abs/1803.02155v2) | 5
**Repeat After Me**. Repeat After Me: Transformers are Better than State Space Models at Copying | Jelassi et al. | 2024 | [2402.01032v2](https://arxiv.org/abs/2402.01032v2) | 20
**Ring Attention**. Ring Attention with Blockwise Transformers for Near-Infinite Context | Liu et al. | 2023 | [2310.01889v4](https://arxiv.org/abs/2310.01889v4) | 16
**Rodimus**. Rodimus\*: Breaking the Accuracy-Efficiency Trade-Off with Efficient Attentions | He et al. | 2024 | [2410.06577v2](https://arxiv.org/abs/2410.06577v2) | 36
**Routing Transformer**. Efficient Content-Based Sparse Attention with Routing Transformers | Roy et al. | 2020 | [2003.05997v5](https://arxiv.org/abs/2003.05997v5) | 24
**RULER**. RULER: What's the Real Context Size of Your Long-Context Language Models? | Hsieh et al. | 2024 | [2404.06654v3](https://arxiv.org/abs/2404.06654v3) | 27
**RWKV-6**. Eagle and Finch: RWKV with Matrix-Valued States and Dynamic Recurrence | Peng et al. | 2024 | [2404.05892v4](https://arxiv.org/abs/2404.05892v4) | 52
**RWKV-7**. RWKV-7 "Goose" with Expressive Dynamic State Evolution | Peng et al. | 2025 | [2503.14456v2](https://arxiv.org/abs/2503.14456v2) | 56
**RWKV-X**. RWKV-X: A Linear Complexity Hybrid Language Model | Hou et al. | 2025 | [2504.21463v2](https://arxiv.org/abs/2504.21463v2) | 13
**S4D**. On the Parameterization and Initialization of Diagonal State Space Models | Gu et al. | 2022 | [2206.11893v2](https://arxiv.org/abs/2206.11893v2) | 23
**S5**. Simplified State Space Layers for Sequence Modeling | Smith et al. | 2022 | [2208.04933v3](https://arxiv.org/abs/2208.04933v3) | 35
**SageAttention**. SageAttention: Accurate 8-Bit Attention for Plug-and-play Inference Acceleration | Zhang et al. | 2024 | [2410.02367v9](https://arxiv.org/abs/2410.02367v9) | 21
**SageAttention2**. SageAttention2: Efficient Attention with Thorough Outlier Smoothing and Per-thread INT4 Quantization | Zhang et al. | 2024 | [2411.10958v7](https://arxiv.org/abs/2411.10958v7) | 23
**SageAttention3**. SageAttention3: Microscaling FP4 Attention for Inference and An Exploration of 8-Bit Training | Zhang et al. | 2025 | [2505.11594v3](https://arxiv.org/abs/2505.11594v3) | 31
**Samba SSM**. Samba: Simple Hybrid State Space Models for Efficient Unlimited Context Language Modeling | Ren et al. | 2024 | [2406.07522v3](https://arxiv.org/abs/2406.07522v3) | 25
**SampleAttention**. SampleAttention: Near-Lossless Acceleration of Long Context LLM Inference with Adaptive Structured Sparse Attention | Zhu et al. | 2024 | [2406.15486v3](https://arxiv.org/abs/2406.15486v3) | 19
**SeerAttention**. SeerAttention: Learning Intrinsic Sparse Attention in Your LLMs | Gao et al. | 2024 | [2410.13276v4](https://arxiv.org/abs/2410.13276v4) | 13
**SeerAttention-R**. SeerAttention-R: Sparse Attention Adaptation for Long Reasoning | Gao et al. | 2025 | [2506.08889v1](https://arxiv.org/abs/2506.08889v1) | 18
**Shortformer**. Shortformer: Better Language Modeling using Shorter Inputs | Press et al. | 2020 | [2012.15832v2](https://arxiv.org/abs/2012.15832v2) | 13
**SLA2**. SLA2: Sparse-Linear Attention with Learnable Routing and Quantization-aware Training | Zhang et al. | 2026 | [2602.12675v2](https://arxiv.org/abs/2602.12675v2) | 25
**Solar Delta Attention**. Solar Delta Attention: Channel-Grouped Decay Gates for Chunkwise Delta-Rule Linear Attention | Kim et al. | 2026 | [2612.08728v1](https://arxiv.org/abs/2612.08728v1) | 30
**SpargeAttention**. SpargeAttention: Accurate and Training-free Sparse Attention Accelerating Any Model Inference | Zhang et al. | 2025 | [2502.18137v8](https://arxiv.org/abs/2502.18137v8) | 18
**SpargeAttention2**. SpargeAttention2: Trainable Sparse Attention via Hybrid Top-k+Top-p Masking and Distillation Fine-Tuning | Zhang et al. | 2026 | [2602.13515v2](https://arxiv.org/abs/2602.13515v2) | 24
**Sparse Attention Bias**. On the Bias of Sparse Attention Prefilling: Where the Question Sits Decides the Score | Nguyen & Tran | 2026 | [2612.28503v1](https://arxiv.org/abs/2612.28503v1) | 12
**Sparse Attention Emergence**. The emergence of sparse attention: impact of data distribution and benefits of repetition | Zucchet et al. | 2025 | [2505.17863v2](https://arxiv.org/abs/2505.17863v2) | 32
**Sparse Delta Memory**. Sparse Delta Memory: Scaling the State of Linear RNNs through Sparsity | Cabannes et al. | 2026 | [2607.07386v2](https://arxiv.org/abs/2607.07386v2) | 33
**Sparse Frontier**. The Sparse Frontier: Sparse Attention Trade-offs in Transformer LLMs | Nawrot et al. | 2025 | [2504.17768v3](https://arxiv.org/abs/2504.17768v3) | 35
**Sparse Sinkhorn Attention**. Sparse Sinkhorn Attention | Tay et al. | 2020 | [2002.11296v1](https://arxiv.org/abs/2002.11296v1) | 10
**Sparse-Linear Attention**. SLA: Beyond Sparsity in Diffusion Transformers via Fine-Tunable Sparse-Linear Attention | Zhang et al. | 2025 | [2509.24006v2](https://arxiv.org/abs/2509.24006v2) | 15
**State Space Attention**. State Space Attention: Learning Context-Dependent Memory Retention | Çakar & Pehlevan | 2026 | [2611.33625v1](https://arxiv.org/abs/2611.33625v1) | 36
**Stick-Breaking Attention**. Scaling Stick-Breaking Attention: An Efficient Implementation and In-depth Study | Tan et al. | 2024 | [2410.17980v2](https://arxiv.org/abs/2410.17980v2) | 17
**Synthesizer**. Synthesizer: Rethinking Self-Attention in Transformer Models | Tay et al. | 2020 | [2005.00743v3](https://arxiv.org/abs/2005.00743v3) | 10
**Titans**. Titans: Learning to Memorize at Test Time | Behrouz et al. | 2024 | [2501.00663v1](https://arxiv.org/abs/2501.00663v1) | 27
**Transformer to RNN**. Fine-Tuning Pre-trained Transformers into Decaying Fast Weights | Mao | 2022 | [2210.04243v1](https://arxiv.org/abs/2210.04243v1) | 8
**TransNormer**. The Devil in Linear Transformer | Qin et al. | 2022 | [2210.10340v1](https://arxiv.org/abs/2210.10340v1) | 17
**TransNormerLLM**. TransNormerLLM: A Faster and Better Large Language Model with Improved TransNormer | Qin et al. | 2023 | [2307.14995v2](https://arxiv.org/abs/2307.14995v2) | 22
**TreeWY**. TreeWY: Speculative Verification for Gated DeltaNet Hybrids | Ghantasala | 2026 | [2608.20961v2](https://arxiv.org/abs/2608.20961v2) | 10
**TTT Layers**. Learning to (Learn at Test Time): RNNs with Expressive Hidden States | Sun et al. | 2024 | [2407.04620v4](https://arxiv.org/abs/2407.04620v4) | 33
**Universal Transformer**. Universal Transformers | Dehghani et al. | 2018 | [1807.03819v3](https://arxiv.org/abs/1807.03819v3) | 23
**XAttention**. XAttention: Block Sparse Attention with Antidiagonal Scoring | Xu et al. | 2025 | [2503.16428v1](https://arxiv.org/abs/2503.16428v1) | 12
**xLSTM**. xLSTM: Extended Long Short-Term Memory | Beck et al. | 2024 | [2405.04517v2](https://arxiv.org/abs/2405.04517v2) | 55
**YOCO**. You Only Cache Once: Decoder-Decoder Architectures for Language Models | Sun et al. | 2024 | [2405.05254v2](https://arxiv.org/abs/2405.05254v2) | 20
**You Only Scan Once**. You Only Scan Once: Efficient Multi-dimension Sequential Modeling with LightNet | Qin et al. | 2024 | [2405.21022v1](https://arxiv.org/abs/2405.21022v1) | 15
**Zamba**. Zamba: A Compact 7B SSM Hybrid Model | Glorioso et al. | 2024 | [2405.16712v1](https://arxiv.org/abs/2405.16712v1) | 12
**Zamba2**. The Zamba2 Suite: Technical Report | Glorioso et al. | 2024 | [2411.15242v1](https://arxiv.org/abs/2411.15242v1) | 11
**ZeroSCROLLS**. ZeroSCROLLS: A Zero-Shot Benchmark for Long Text Understanding | Shaham et al. | 2023 | [2305.14196v3](https://arxiv.org/abs/2305.14196v3) | 13
**Zoology**. Zoology: Measuring and Improving Recall in Efficient Language Models | Arora et al. | 2023 | [2312.04927v1](https://arxiv.org/abs/2312.04927v1) | 69

## Языковые модели

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**ALBERT**. ALBERT: A Lite BERT for Self-supervised Learning of Language Representations | Lan et al. | 2019 | [1909.11942v6](https://arxiv.org/abs/1909.11942v6) | 17
**ALiBi**. Train Short, Test Long: Attention with Linear Biases Enables Input Length Extrapolation | Press et al. | 2021 | [2108.12409v2](https://arxiv.org/abs/2108.12409v2) | 25
**Back-Translation**. Improving Neural Machine Translation Models with Monolingual Data | Sennrich et al. | 2015 | [1511.06709v4](https://arxiv.org/abs/1511.06709v4) | 11
**Baichuan 2**. Baichuan 2: Open Large-scale Language Models | Yang et al. | 2023 | [2309.10305v4](https://arxiv.org/abs/2309.10305v4) | 28
**BART**. BART: Denoising Sequence-to-Sequence Pre-training for Natural Language Generation, Translation, and Comprehension | Lewis et al. | 2019 | [1910.13461v1](https://arxiv.org/abs/1910.13461v1) | 10
**BERT**. BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding | Devlin et al. | 2018 | [1810.04805v2](https://arxiv.org/abs/1810.04805v2) | 16
**Beyond Chinchilla**. Beyond Chinchilla-Optimal: Accounting for Inference in Language Model Scaling Laws | Sardana et al. | 2023 | [2401.00448v3](https://arxiv.org/abs/2401.00448v3) | 16
**Big Bird**. Big Bird: Transformers for Longer Sequences | Zaheer et al. | 2020 | [2007.14062v2](https://arxiv.org/abs/2007.14062v2) | 42
**BLOOM**. BLOOM: A 176B-Parameter Open-Access Multilingual Language Model | Workshop et al. | 2022 | [2211.05100v4](https://arxiv.org/abs/2211.05100v4) | 73
**BPE**. Neural Machine Translation of Rare Words with Subword Units | Sennrich et al. | 2015 | [1508.07909v5](https://arxiv.org/abs/1508.07909v5) | 11
**Byte-Level BPE**. Neural Machine Translation with Byte-Level Subwords | Wang et al. | 2019 | [1909.03341v2](https://arxiv.org/abs/1909.03341v2) | 7
**Chinchilla**. Training Compute-Optimal Large Language Models | Hoffmann et al. | 2022 | [2203.15556v1](https://arxiv.org/abs/2203.15556v1) | 36
**Code Llama**. Code Llama: Open Foundation Models for Code | Rozière et al. | 2023 | [2308.12950v3](https://arxiv.org/abs/2308.12950v3) | 48
**CodeGemma**. CodeGemma: Open Code Models Based on Gemma | Team et al. | 2024 | [2406.11409v2](https://arxiv.org/abs/2406.11409v2) | 11
**Codex**. Evaluating Large Language Models Trained on Code | Chen et al. | 2021 | [2107.03374v2](https://arxiv.org/abs/2107.03374v2) | 35
**Compact Language Models**. Compact Language Models via Pruning and Knowledge Distillation | Muralidharan et al. | 2024 | [2407.14679v2](https://arxiv.org/abs/2407.14679v2) | 21
**Continual Pretraining**. Simple and Scalable Strategies to Continually Pre-train Large Language Models | Ibrahim et al. | 2024 | [2403.08763v4](https://arxiv.org/abs/2403.08763v4) | 45
**ConvS2S**. Convolutional Sequence to Sequence Learning | Gehring et al. | 2017 | [1705.03122v3](https://arxiv.org/abs/1705.03122v3) | 15
**CTRL LM**. CTRL: A Conditional Transformer Language Model for Controllable Generation | Keskar et al. | 2019 | [1909.05858v2](https://arxiv.org/abs/1909.05858v2) | 18
**Data Mixing Laws**. Data Mixing Laws: Optimizing Data Mixtures by Predicting Language Modeling Performance | Ye et al. | 2024 | [2403.16952v2](https://arxiv.org/abs/2403.16952v2) | 27
**Data Mixing Survey**. Data Mixing for Large Language Models Pretraining: A Survey and Outlook | Chen et al. | 2026 | [2604.16380v1](https://arxiv.org/abs/2604.16380v1) | 41
**Data-Constrained Scaling**. Scaling Data-Constrained Language Models | Muennighoff et al. | 2023 | [2305.16264v5](https://arxiv.org/abs/2305.16264v5) | 50
**DataComp-LM**. DataComp-LM: In search of the next generation of training sets for language models | Li et al. | 2024 | [2406.11794v4](https://arxiv.org/abs/2406.11794v4) | 89
**DeBERTa**. DeBERTa: Decoding-enhanced BERT with Disentangled Attention | He et al. | 2020 | [2006.03654v6](https://arxiv.org/abs/2006.03654v6) | 23
**DeepSeek LLM**. DeepSeek LLM: Scaling Open-Source Language Models with Longtermism | DeepSeek-AI et al. | 2024 | [2401.02954v1](https://arxiv.org/abs/2401.02954v1) | 48
**DeepSeek-Coder**. DeepSeek-Coder: When the Large Language Model Meets Programming -- The Rise of Code Intelligence | Guo et al. | 2024 | [2401.14196v2](https://arxiv.org/abs/2401.14196v2) | 23
**DeepSeek-Coder-V2**. DeepSeek-Coder-V2: Breaking the Barrier of Closed-Source Models in Code Intelligence | DeepSeek-AI et al. | 2024 | [2406.11931v1](https://arxiv.org/abs/2406.11931v1) | 19
**DeepSeek-R1**. DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning | DeepSeek-AI et al. | 2025 | [2501.12948v2](https://arxiv.org/abs/2501.12948v2) | 86
**DeepSeek-V2**. DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model | DeepSeek-AI et al. | 2024 | [2405.04434v5](https://arxiv.org/abs/2405.04434v5) | 52
**DeepSeek-V3**. DeepSeek-V3 Technical Report | DeepSeek-AI et al. | 2024 | [2412.19437v2](https://arxiv.org/abs/2412.19437v2) | 53
**DeepSeek-V3 Systems**. Insights into DeepSeek-V3: Scaling Challenges and Reflections on Hardware for AI Architectures | Zhao et al. | 2025 | [2505.09343v2](https://arxiv.org/abs/2505.09343v2) | 15
**DeepSeek-V3.2**. DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models | DeepSeek-AI et al. | 2025 | [2512.02556v1](https://arxiv.org/abs/2512.02556v1) | 23
**DeepSeek-V4**. DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence | DeepSeek-AI et al. | 2026 | [2606.19348v1](https://arxiv.org/abs/2606.19348v1) | 58
**DistilBERT**. DistilBERT, a distilled version of BERT: smaller, faster, cheaper and lighter | Sanh et al. | 2019 | [1910.01108v4](https://arxiv.org/abs/1910.01108v4) | 5
**Dolma**. Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research | Soldaini et al. | 2024 | [2402.00159v2](https://arxiv.org/abs/2402.00159v2) | 64
**DoReMi**. DoReMi: Optimizing Data Mixtures Speeds Up Language Model Pretraining | Xie et al. | 2023 | [2305.10429v4](https://arxiv.org/abs/2305.10429v4) | 27
**DyT**. Transformers without Normalization | Zhu et al. | 2025 | [2503.10622v2](https://arxiv.org/abs/2503.10622v2) | 19
**ELECTRA**. ELECTRA: Pre-training Text Encoders as Discriminators Rather Than Generators | Clark et al. | 2020 | [2003.10555v1](https://arxiv.org/abs/2003.10555v1) | 18
**ELMo**. Deep contextualized word representations | Peters et al. | 2018 | [1802.05365v2](https://arxiv.org/abs/1802.05365v2) | 15
**Falcon LLM**. The Falcon Series of Open Language Models | Almazrouei et al. | 2023 | [2311.16867v2](https://arxiv.org/abs/2311.16867v2) | 57
**FineWeb**. The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale | Penedo et al. | 2024 | [2406.17557v2](https://arxiv.org/abs/2406.17557v2) | 38
**FineWeb2**. FineWeb2: One Pipeline to Scale Them All -- Adapting Pre-Training Data Processing to Every Language | Penedo et al. | 2025 | [2506.20920v1](https://arxiv.org/abs/2506.20920v1) | 59
**Galactica**. Galactica: A Large Language Model for Science | Taylor et al. | 2022 | [2211.09085v1](https://arxiv.org/abs/2211.09085v1) | 58
**Gemini 1.0**. Gemini: A Family of Highly Capable Multimodal Models | Team et al. | 2023 | [2312.11805v5](https://arxiv.org/abs/2312.11805v5) | 90
**Gemini 1.5**. Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context | Team et al. | 2024 | [2403.05530v5](https://arxiv.org/abs/2403.05530v5) | 154
**Gemini 2.5**. Gemini 2.5: Pushing the Frontier with Advanced Reasoning, Multimodality, Long Context, and Next Generation Agentic Capabilities | Comanici et al. | 2025 | [2507.06261v6](https://arxiv.org/abs/2507.06261v6) | 73
**Gemma 1**. Gemma: Open Models Based on Gemini Research and Technology | Team et al. | 2024 | [2403.08295v4](https://arxiv.org/abs/2403.08295v4) | 17
**Gemma 2**. Gemma 2: Improving Open Language Models at a Practical Size | Team et al. | 2024 | [2408.00118v3](https://arxiv.org/abs/2408.00118v3) | 21
**Gemma 3**. Gemma 3 Technical Report | Team et al. | 2025 | [2503.19786v1](https://arxiv.org/abs/2503.19786v1) | 25
**Gemma 4**. Gemma 4 Technical Report | Team et al. | 2026 | [2607.02770v2](https://arxiv.org/abs/2607.02770v2) | 17
**GIT**. GIT: A Generative Image-to-text Transformer for Vision and Language | Wang et al. | 2022 | [2205.14100v5](https://arxiv.org/abs/2205.14100v5) | 49
**GLM-4.5**. GLM-4.5: Agentic, Reasoning, and Coding (ARC) Foundation Models | Team et al. | 2025 | [2508.06471v1](https://arxiv.org/abs/2508.06471v1) | 26
**GNMT**. Google's Neural Machine Translation System: Bridging the Gap between Human and Machine Translation | Wu et al. | 2016 | [1609.08144v2](https://arxiv.org/abs/1609.08144v2) | 23
**GPT-3**. Language Models are Few-Shot Learners | Brown et al. | 2020 | [2005.14165v4](https://arxiv.org/abs/2005.14165v4) | 75
**GPT-4**. GPT-4 Technical Report | OpenAI et al. | 2023 | [2303.08774v6](https://arxiv.org/abs/2303.08774v6) | 100
**GPT-NeoX**. GPT-NeoX-20B: An Open-Source Autoregressive Language Model | Black et al. | 2022 | [2204.06745v1](https://arxiv.org/abs/2204.06745v1) | 42
**GRU**. Learning Phrase Representations using RNN Encoder-Decoder for Statistical Machine Translation | Cho et al. | 2014 | [1406.1078v3](https://arxiv.org/abs/1406.1078v3) | 15
**GRU Evaluation**. Empirical Evaluation of Gated Recurrent Neural Networks on Sequence Modeling | Chung et al. | 2014 | [1412.3555v1](https://arxiv.org/abs/1412.3555v1) | 9
**GShard**. GShard: Scaling Giant Models with Conditional Computation and Automatic Sharding | Lepikhin et al. | 2020 | [2006.16668v1](https://arxiv.org/abs/2006.16668v1) | 35
**H3**. Hungry Hungry Hippos: Towards Language Modeling with State Space Models | Fu et al. | 2022 | [2212.14052v3](https://arxiv.org/abs/2212.14052v3) | 27
**Hierarchical Reasoning Model**. Hierarchical Reasoning Model | Wang et al. | 2025 | [2506.21734v4](https://arxiv.org/abs/2506.21734v4) | 24
**HLAT**. HLAT: High-quality Large Language Model Pre-trained on AWS Trainium | Fan et al. | 2024 | [2404.10630v2](https://arxiv.org/abs/2404.10630v2) | 10
**Hunyuan-Large**. Hunyuan-Large: An Open-Source MoE Model with 52 Billion Activated Parameters by Tencent | Sun et al. | 2024 | [2411.02265v3](https://arxiv.org/abs/2411.02265v3) | 18
**Hybrid Model Ablation**. Component Ablation for Efficient Hybrid Language Model Architectures: Performance, Resilience, and Compression Implications | Borobia et al. | 2026 | [2603.22473v2](https://arxiv.org/abs/2603.22473v2) | 25
**Hyena**. Hyena Hierarchy: Towards Larger Convolutional Language Models | Poli et al. | 2023 | [2302.10866v3](https://arxiv.org/abs/2302.10866v3) | 38
**In-Context Pretraining**. In-context Pretraining: Language Modeling Beyond Document Boundaries | Shi et al. | 2023 | [2310.10638v6](https://arxiv.org/abs/2310.10638v6) | 16
**INTELLECT-1**. INTELLECT-1 Technical Report | Jaghouar et al. | 2024 | [2412.01152v1](https://arxiv.org/abs/2412.01152v1) | 19
**Kimi K2**. Kimi K2: Open Agentic Intelligence | Team et al. | 2025 | [2507.20534v2](https://arxiv.org/abs/2507.20534v2) | 32
**Language Model Scaling**. Scaling Language Models: Methods, Analysis & Insights from Training Gopher | Rae et al. | 2021 | [2112.11446v2](https://arxiv.org/abs/2112.11446v2) | 120
**LayerNorm**. Layer Normalization | Ba et al. | 2016 | [1607.06450v1](https://arxiv.org/abs/1607.06450v1) | 14
**Linformer**. Linformer: Self-Attention with Linear Complexity | Wang et al. | 2020 | [2006.04768v3](https://arxiv.org/abs/2006.04768v3) | 12
**LLaMA**. LLaMA: Open and Efficient Foundation Language Models | Touvron et al. | 2023 | [2302.13971v1](https://arxiv.org/abs/2302.13971v1) | 27
**Llama 2**. Llama 2: Open Foundation and Fine-Tuned Chat Models | Touvron et al. | 2023 | [2307.09288v2](https://arxiv.org/abs/2307.09288v2) | 77
**Llama 3**. The Llama 3 Herd of Models | Grattafiori et al. | 2024 | [2407.21783v3](https://arxiv.org/abs/2407.21783v3) | 92
**LLM Survey**. A Survey of Large Language Models | Zhao et al. | 2023 | [2303.18223v19](https://arxiv.org/abs/2303.18223v19) | 144
**LongCat-Flash**. LongCat-Flash Technical Report | Team et al. | 2025 | [2509.01322v2](https://arxiv.org/abs/2509.01322v2) | 36
**Longformer**. Longformer: The Long-Document Transformer | Beltagy et al. | 2020 | [2004.05150v2](https://arxiv.org/abs/2004.05150v2) | 17
**LongRoPE**. LongRoPE: Extending LLM Context Window Beyond 2 Million Tokens | Ding et al. | 2024 | [2402.13753v1](https://arxiv.org/abs/2402.13753v1) | 13
**Looped Transformers**. Looped Transformers are Better at Learning Learning Algorithms | Yang et al. | 2023 | [2311.12424v3](https://arxiv.org/abs/2311.12424v3) | 22
**LSTM Survey**. LSTM: A Search Space Odyssey | Greff et al. | 2015 | [1503.04069v2](https://arxiv.org/abs/1503.04069v2) | 12
**Luong Attention**. Effective Approaches to Attention-based Neural Machine Translation | Luong et al. | 2015 | [1508.04025v5](https://arxiv.org/abs/1508.04025v5) | 11
**Magistral**. Magistral | Mistral-AI et al. | 2025 | [2506.10910v1](https://arxiv.org/abs/2506.10910v1) | 23
**Mamba**. Mamba: Linear-Time Sequence Modeling with Selective State Spaces | Gu & Dao | 2023 | [2312.00752v2](https://arxiv.org/abs/2312.00752v2) | 36
**Mamba-2**. Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality | Dao & Gu | 2024 | [2405.21060v1](https://arxiv.org/abs/2405.21060v1) | 52
**MathPile**. MathPile: A Billion-Token-Scale Pretraining Corpus for Math | Wang et al. | 2023 | [2312.17120v2](https://arxiv.org/abs/2312.17120v2) | 43
**MEMIT**. Mass-Editing Memory in a Transformer | Meng et al. | 2022 | [2210.07229v2](https://arxiv.org/abs/2210.07229v2) | 21
**mHC**. mHC: Manifold-Constrained Hyper-Connections | Xie et al. | 2025 | [2512.24880v2](https://arxiv.org/abs/2512.24880v2) | 19
**MiniCPM**. MiniCPM: Unveiling the Potential of Small Language Models with Scalable Training Strategies | Hu et al. | 2024 | [2404.06395v3](https://arxiv.org/abs/2404.06395v3) | 32
**MiniCPM4**. MiniCPM4: Ultra-Efficient LLMs on End Devices | Team et al. | 2025 | [2506.07900v2](https://arxiv.org/abs/2506.07900v2) | 44
**Ministral 3**. Ministral 3 | Liu et al. | 2026 | [2601.08584v1](https://arxiv.org/abs/2601.08584v1) | 14
**Mistral 7B**. Mistral 7B | Jiang et al. | 2023 | [2310.06825v1](https://arxiv.org/abs/2310.06825v1) | 9
**Mixtral**. Mixtral of Experts | Jiang et al. | 2024 | [2401.04088v1](https://arxiv.org/abs/2401.04088v1) | 13
**Mixture-of-Depths**. Mixture-of-Depths: Dynamically allocating compute in transformer-based language models | Raposo et al. | 2024 | [2404.02258v1](https://arxiv.org/abs/2404.02258v1) | 14
**Model Collapse**. Is Model Collapse Inevitable? Breaking the Curse of Recursion by Accumulating Real and Synthetic Data | Gerstgrasser et al. | 2024 | [2404.01413v2](https://arxiv.org/abs/2404.01413v2) | 29
**Multi-Query Attention**. Fast Transformer Decoding: One Write-Head is All You Need | Shazeer | 2019 | [1911.02150v1](https://arxiv.org/abs/1911.02150v1) | 9
**Negative Sampling**. Distributed Representations of Words and Phrases and their Compositionality | Mikolov et al. | 2013 | [1310.4546v1](https://arxiv.org/abs/1310.4546v1) | 9
**Nemotron 3 Super**. Nemotron 3 Super: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning | NVIDIA et al. | 2026 | [2604.12374v1](https://arxiv.org/abs/2604.12374v1) | 51
**Nested Learning**. Nested Learning: The Illusion of Deep Learning Architectures | Behrouz et al. | 2025 | [2512.24695v1](https://arxiv.org/abs/2512.24695v1) | 52
**Neural Machine Translation**. Neural Machine Translation by Jointly Learning to Align and Translate | Bahdanau et al. | 2014 | [1409.0473v7](https://arxiv.org/abs/1409.0473v7) | 15
**OLMo**. OLMo: Accelerating the Science of Language Models | Groeneveld et al. | 2024 | [2402.00838v4](https://arxiv.org/abs/2402.00838v4) | 21
**OLMo 3**. Olmo 3 | Olmo et al. | 2025 | [2512.13961v2](https://arxiv.org/abs/2512.13961v2) | 118
**OLMo Hybrid**. Olmo Hybrid: From Theory to Practice and Back | Merrill et al. | 2026 | [2604.03444v4](https://arxiv.org/abs/2604.03444v4) | 70
**One Model to Learn Them All**. One Model To Learn Them All | Kaiser et al. | 2017 | [1706.05137v1](https://arxiv.org/abs/1706.05137v1) | 10
**OpenELM**. OpenELM: An Efficient Language Model Family with Open Training and Inference Framework | Mehta et al. | 2024 | [2404.14619v2](https://arxiv.org/abs/2404.14619v2) | 10
**OPT**. OPT: Open Pre-trained Transformer Language Models | Zhang et al. | 2022 | [2205.01068v4](https://arxiv.org/abs/2205.01068v4) | 30
**Optimal Data Mixtures**. Scaling Laws for Optimal Data Mixtures | Shukor et al. | 2025 | [2507.09404v2](https://arxiv.org/abs/2507.09404v2) | 25
**PaLM**. PaLM: Scaling Language Modeling with Pathways | Chowdhery et al. | 2022 | [2204.02311v5](https://arxiv.org/abs/2204.02311v5) | 87
**PaLM 2**. PaLM 2 Technical Report | Anil et al. | 2023 | [2305.10403v3](https://arxiv.org/abs/2305.10403v3) | 93
**Performer**. Rethinking Attention with Performers | Choromanski et al. | 2020 | [2009.14794v4](https://arxiv.org/abs/2009.14794v4) | 38
**Phi-1.5**. Textbooks Are All You Need II: phi-1.5 technical report | Li et al. | 2023 | [2309.05463v1](https://arxiv.org/abs/2309.05463v1) | 16
**Phi-3**. Phi-3 Technical Report: A Highly Capable Language Model Locally on Your Phone | Abdin et al. | 2024 | [2404.14219v4](https://arxiv.org/abs/2404.14219v4) | 24
**Phi-4**. Phi-4 Technical Report | Abdin et al. | 2024 | [2412.08905v1](https://arxiv.org/abs/2412.08905v1) | 36
**Phi-4-Mini**. Phi-4-Mini Technical Report: Compact yet Powerful Multimodal Language Models via Mixture-of-LoRAs | Microsoft et al. | 2025 | [2503.01743v2](https://arxiv.org/abs/2503.01743v2) | 39
**Physics of Language Models**. Physics of Language Models: Part 1, Learning Hierarchical Language Structures | Allen-Zhu & Li | 2023 | [2305.13673v4](https://arxiv.org/abs/2305.13673v4) | 46
**Pointer Networks**. Pointer Networks | Vinyals et al. | 2015 | [1506.03134v2](https://arxiv.org/abs/1506.03134v2) | 9
**Position Interpolation**. Extending Context Window of Large Language Models via Positional Interpolation | Chen et al. | 2023 | [2306.15595v2](https://arxiv.org/abs/2306.15595v2) | 18
**Post-LN**. Post-LayerNorm Is Back: Stable, ExpressivE, and Deep | Chen & Wei | 2026 | [2601.19895v2](https://arxiv.org/abs/2601.19895v2) | 23
**Pythia**. Pythia: A Suite for Analyzing Large Language Models Across Training and Scaling | Biderman et al. | 2023 | [2304.01373v2](https://arxiv.org/abs/2304.01373v2) | 34
**Qwen**. Qwen Technical Report | Bai et al. | 2023 | [2309.16609v1](https://arxiv.org/abs/2309.16609v1) | 59
**Qwen2**. Qwen2 Technical Report | Yang et al. | 2024 | [2407.10671v4](https://arxiv.org/abs/2407.10671v4) | 26
**Qwen2.5**. Qwen2.5 Technical Report | Qwen et al. | 2024 | [2412.15115v2](https://arxiv.org/abs/2412.15115v2) | 26
**Qwen2.5-Coder**. Qwen2.5-Coder Technical Report | Hui et al. | 2024 | [2409.12186v3](https://arxiv.org/abs/2409.12186v3) | 32
**Qwen2.5-Math**. Qwen2.5-Math Technical Report: Toward Mathematical Expert Model via Self-Improvement | Yang et al. | 2024 | [2409.12122v1](https://arxiv.org/abs/2409.12122v1) | 39
**Qwen3**. Qwen3 Technical Report | Yang et al. | 2025 | [2505.09388v1](https://arxiv.org/abs/2505.09388v1) | 35
**Qwen3-Coder-Next**. Qwen3-Coder-Next Technical Report | Cao et al. | 2026 | [2603.00729v1](https://arxiv.org/abs/2603.00729v1) | 23
**RedPajama**. RedPajama: an Open Dataset for Training Large Language Models | Weber et al. | 2024 | [2411.12372v1](https://arxiv.org/abs/2411.12372v1) | 30
**RefinedWeb**. The RefinedWeb Dataset for Falcon LLM: Outperforming Curated Corpora with Web Data, and Web Data Only | Penedo et al. | 2023 | [2306.01116v1](https://arxiv.org/abs/2306.01116v1) | 32
**Reformer**. Reformer: The Efficient Transformer | Kitaev et al. | 2020 | [2001.04451v2](https://arxiv.org/abs/2001.04451v2) | 12
**RetNet**. Retentive Network: A Successor to Transformer for Large Language Models | Sun et al. | 2023 | [2307.08621v4](https://arxiv.org/abs/2307.08621v4) | 14
**RoBERTa**. RoBERTa: A Robustly Optimized BERT Pretraining Approach | Liu et al. | 2019 | [1907.11692v1](https://arxiv.org/abs/1907.11692v1) | 13
**RWKV**. RWKV: Reinventing RNNs for the Transformer Era | Peng et al. | 2023 | [2305.13048v2](https://arxiv.org/abs/2305.13048v2) | 30
**S4**. Efficiently Modeling Long Sequences with Structured State Spaces | Gu et al. | 2021 | [2111.00396v3](https://arxiv.org/abs/2111.00396v3) | 32
**Scaling Laws**. Scaling Laws for Neural Language Models | Kaplan et al. | 2020 | [2001.08361v1](https://arxiv.org/abs/2001.08361v1) | 30
**SemDeDup**. SemDeDup: Data-efficient learning at web-scale through semantic deduplication | Abbas et al. | 2023 | [2303.09540v3](https://arxiv.org/abs/2303.09540v3) | 34
**SentencePiece**. SentencePiece: A simple and language independent subword tokenizer and detokenizer for Neural Text Processing | Kudo & Richardson | 2018 | [1808.06226v1](https://arxiv.org/abs/1808.06226v1) | 6
**Seq2Seq**. Sequence to Sequence Learning with Neural Networks | Sutskever et al. | 2014 | [1409.3215v3](https://arxiv.org/abs/1409.3215v3) | 9
**Sparse Transformer**. Generating Long Sequences with Sparse Transformers | Child et al. | 2019 | [1904.10509v1](https://arxiv.org/abs/1904.10509v1) | 10
**Sparsely-Gated MoE**. Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer | Shazeer et al. | 2017 | [1701.06538v1](https://arxiv.org/abs/1701.06538v1) | 19
**SpikeGPT**. SpikeGPT: Generative Pre-trained Language Model with Spiking Neural Networks | Zhu et al. | 2023 | [2302.13939v5](https://arxiv.org/abs/2302.13939v5) | 25
**StarCoder**. StarCoder: may the source be with you! | Li et al. | 2023 | [2305.06161v2](https://arxiv.org/abs/2305.06161v2) | 55
**StarCoder2**. StarCoder 2 and The Stack v2: The Next Generation | Lozhkov et al. | 2024 | [2402.19173v1](https://arxiv.org/abs/2402.19173v1) | 61
**Subword Regularization**. Subword Regularization: Improving Neural Network Translation Models with Multiple Subword Candidates | Kudo | 2018 | [1804.10959v1](https://arxiv.org/abs/1804.10959v1) | 10
**SwiGLU**. GLU Variants Improve Transformer | Shazeer | 2020 | [2002.05202v1](https://arxiv.org/abs/2002.05202v1) | 5
**Switch Transformers**. Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity | Fedus et al. | 2021 | [2101.03961v3](https://arxiv.org/abs/2101.03961v3) | 40
**Synthetic Pretraining Survey**. Demystifying Synthetic Data in LLM Pre-training: A Systematic Study of Scaling Laws, Benefits, and Pitfalls | Kang et al. | 2025 | [2510.01631v1](https://arxiv.org/abs/2510.01631v1) | 24
**T5**. Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer | Raffel et al. | 2019 | [1910.10683v4](https://arxiv.org/abs/1910.10683v4) | 67
**Textbooks**. Textbooks Are All You Need | Gunasekar et al. | 2023 | [2306.11644v2](https://arxiv.org/abs/2306.11644v2) | 26
**The Pile**. The Pile: An 800GB Dataset of Diverse Text for Language Modeling | Gao et al. | 2020 | [2101.00027v1](https://arxiv.org/abs/2101.00027v1) | 39
**TinyStories**. TinyStories: How Small Can Language Models Be and Still Speak Coherent English? | Eldan & Li | 2023 | [2305.07759v2](https://arxiv.org/abs/2305.07759v2) | 27
**Training Data Deduplication**. Deduplicating Training Data Makes Language Models Better | Lee et al. | 2021 | [2107.06499v2](https://arxiv.org/abs/2107.06499v2) | 22
**Transformer**. Attention Is All You Need | Vaswani et al. | 2017 | [1706.03762v7](https://arxiv.org/abs/1706.03762v7) | 15
**Transformer-XL**. Transformer-XL: Attentive Language Models Beyond a Fixed-Length Context | Dai et al. | 2019 | [1901.02860v3](https://arxiv.org/abs/1901.02860v3) | 20
**UL2**. UL2: Unifying Language Learning Paradigms | Tay et al. | 2022 | [2205.05131v3](https://arxiv.org/abs/2205.05131v3) | 39
**ULMFiT**. Universal Language Model Fine-tuning for Text Classification | Howard & Ruder | 2018 | [1801.06146v5](https://arxiv.org/abs/1801.06146v5) | 12
**V-MoE**. Scaling Vision with Sparse Mixture of Experts | Riquelme et al. | 2021 | [2106.05974v1](https://arxiv.org/abs/2106.05974v1) | 43
**VaultGemma**. VaultGemma: A Differentially Private Gemma Model | Sinha et al. | 2025 | [2510.15001v2](https://arxiv.org/abs/2510.15001v2) | 8
**Word2Vec**. Efficient Estimation of Word Representations in Vector Space | Mikolov et al. | 2013 | [1301.3781v3](https://arxiv.org/abs/1301.3781v3) | 12
**XLM-R**. Unsupervised Cross-lingual Representation Learning at Scale | Conneau et al. | 2019 | [1911.02116v2](https://arxiv.org/abs/1911.02116v2) | 12
**XLNet**. XLNet: Generalized Autoregressive Pretraining for Language Understanding | Yang et al. | 2019 | [1906.08237v2](https://arxiv.org/abs/1906.08237v2) | 18
**YaRN**. YaRN: Efficient Context Window Extension of Large Language Models | Peng et al. | 2023 | [2309.00071v3](https://arxiv.org/abs/2309.00071v3) | 20
**Yi-Base**. Yi: Open Foundation Models by 01.AI | AI et al. | 2024 | [2403.04652v3](https://arxiv.org/abs/2403.04652v3) | 26

## Оптимизация

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**1-bit Adam**. 1-bit Adam: Communication Efficient Large-Scale Training with Adam's Convergence Speed | Tang et al. | 2021 | [2102.02888v2](https://arxiv.org/abs/2102.02888v2) | 21
**4-bit Optimizers**. Memory Efficient Optimizers with 4-bit States | Li et al. | 2023 | [2309.01507v3](https://arxiv.org/abs/2309.01507v3) | 36
**4-bit Shampoo**. 4-bit Shampoo for Memory-Efficient Network Training | Wang et al. | 2024 | [2405.18144v3](https://arxiv.org/abs/2405.18144v3) | 27
**8-bit Optimizers**. 8-bit Optimizers via Block-wise Quantization | Dettmers et al. | 2021 | [2110.02861v2](https://arxiv.org/abs/2110.02861v2) | 20
**ACProp**. Momentum Centering and Asynchronous Update for Adaptive Gradient Methods | Zhuang et al. | 2021 | [2110.05454v3](https://arxiv.org/abs/2110.05454v3) | 33
**AdaBelief**. AdaBelief Optimizer: Adapting Stepsizes by the Belief in Observed Gradients | Zhuang et al. | 2020 | [2010.07468v5](https://arxiv.org/abs/2010.07468v5) | 30
**AdaBound**. Adaptive Gradient Methods with Dynamic Bound of Learning Rate | Luo et al. | 2019 | [1902.09843v1](https://arxiv.org/abs/1902.09843v1) | 19
**AdaCliP**. AdaCliP: Adaptive Clipping for Private SGD | Pichapati et al. | 2019 | [1908.07643v2](https://arxiv.org/abs/1908.07643v2) | 19
**AdaDelta**. ADADELTA: An Adaptive Learning Rate Method | Zeiler | 2012 | [1212.5701v1](https://arxiv.org/abs/1212.5701v1) | 6
**Adafactor**. Adafactor: Adaptive Learning Rates with Sublinear Memory Cost | Shazeer & Stern | 2018 | [1804.04235v1](https://arxiv.org/abs/1804.04235v1) | 9
**AdaFisher**. AdaFisher: Adaptive Second Order Optimization via Fisher Information | Gomes et al. | 2024 | [2405.16397v3](https://arxiv.org/abs/2405.16397v3) | 42
**AdaGC**. AdaGC: Enhancing LLM Pretraining Stability via Adaptive Gradient Clipping | Wang et al. | 2025 | [2502.11034v4](https://arxiv.org/abs/2502.11034v4) | 28
**AdaHessian**. ADAHESSIAN: An Adaptive Second Order Optimizer for Machine Learning | Yao et al. | 2020 | [2006.00719v3](https://arxiv.org/abs/2006.00719v3) | 18
**AdaLOMO**. AdaLomo: Low-memory Optimization with Adaptive Learning Rate | Lv et al. | 2023 | [2310.10195v3](https://arxiv.org/abs/2310.10195v3) | 17
**Adam**. Adam: A Method for Stochastic Optimization | Kingma & Ba | 2014 | [1412.6980v9](https://arxiv.org/abs/1412.6980v9) | 15
**Adam and Adagrad Proof**. A Simple Convergence Proof of Adam and Adagrad | Défossez et al. | 2020 | [2003.02395v3](https://arxiv.org/abs/2003.02395v3) | 30
**Adam Convergence Conditions**. A Sufficient Condition for Convergences of Adam and RMSProp | Zou et al. | 2018 | [1811.09358v3](https://arxiv.org/abs/1811.09358v3) | 24
**Adam-mini**. Adam-mini: Use Fewer Learning Rates To Gain More | Zhang et al. | 2024 | [2406.16793v7](https://arxiv.org/abs/2406.16793v7) | 31
**Adam-SGD Gap**. Revisiting the Adam-SGD Gap in LLM Pre-Training: The Role of Large Effective Learning Rates | Glentis et al. | 2026 | [2605.17787v2](https://arxiv.org/abs/2605.17787v2) | 30
**AdaMeZO**. AdaMeZO: Adam-style Zeroth-Order Optimizer for LLM Fine-tuning Without Maintaining the Moments | Cai et al. | 2026 | [2605.00650v1](https://arxiv.org/abs/2605.00650v1) | 22
**AdamP**. AdamP: Slowing Down the Slowdown for Momentum Optimizers on Scale-invariant Weights | Heo et al. | 2020 | [2006.08217v3](https://arxiv.org/abs/2006.08217v3) | 27
**AdaMuon**. AdaMuon: Adaptive Muon Optimizer | Si et al. | 2025 | [2507.11005v3](https://arxiv.org/abs/2507.11005v3) | 18
**AdamW**. Decoupled Weight Decay Regularization | Loshchilov & Hutter | 2017 | [1711.05101v3](https://arxiv.org/abs/1711.05101v3) | 19
**Adan**. Adan: Adaptive Nesterov Momentum Algorithm for Faster Optimizing Deep Models | Xie et al. | 2022 | [2208.06677v5](https://arxiv.org/abs/2208.06677v5) | 29
**Adaptive Gradient Generalization**. The Marginal Value of Adaptive Gradient Methods in Machine Learning | Wilson et al. | 2017 | [1705.08292v2](https://arxiv.org/abs/1705.08292v2) | 14
**Adaptive Gradient Scaling**. On the SDEs and Scaling Rules for Adaptive Gradient Algorithms | Malladi et al. | 2022 | [2205.10287v3](https://arxiv.org/abs/2205.10287v3) | 46
**Adaptive SGD Steps**. On the Convergence of Stochastic Gradient Descent with Adaptive Stepsizes | Li & Orabona | 2018 | [1805.08114v3](https://arxiv.org/abs/1805.08114v3) | 15
**AdEMAMix**. The AdEMAMix Optimizer: Better, Faster, Older | Pagliardini et al. | 2024 | [2409.03137v2](https://arxiv.org/abs/2409.03137v2) | 42
**ADOPT Optimizer**. ADOPT: Modified Adam Can Converge with Any \$β_2\$ with the Optimal Rate | Taniguchi et al. | 2024 | [2411.02853v3](https://arxiv.org/abs/2411.02853v3) | 39
**Amos Optimizer**. Amos: An Adam-style Optimizer with Adaptive Weight Decay towards Model-Oriented Scale | Tian & Parikh | 2022 | [2210.11693v2](https://arxiv.org/abs/2210.11693v2) | 22
**AMSGrad**. On the Convergence of Adam and Beyond | Reddi et al. | 2019 | [1904.09237v1](https://arxiv.org/abs/1904.09237v1) | 23
**APOLLO**. APOLLO: SGD-like Memory, AdamW-level Performance | Zhu et al. | 2024 | [2412.05270v4](https://arxiv.org/abs/2412.05270v4) | 24
**ASGO**. ASGO: Adaptive Structured Gradient Optimization | An et al. | 2025 | [2503.20762v3](https://arxiv.org/abs/2503.20762v3) | 39
**BAdam**. BAdam: A Memory Efficient Full Parameter Optimization Method for Large Language Models | Luo et al. | 2024 | [2404.02827v3](https://arxiv.org/abs/2404.02827v3) | 26
**Batch Size vs LR**. Don't Decay the Learning Rate, Increase the Batch Size | Smith et al. | 2017 | [1711.00489v2](https://arxiv.org/abs/1711.00489v2) | 11
**BatchNorm**. Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift | Ioffe & Szegedy | 2015 | [1502.03167v3](https://arxiv.org/abs/1502.03167v3) | 11
**CARPS**. carps: A Framework for Comparing N Hyperparameter Optimizers on M Benchmarks | Benjamins et al. | 2025 | [2506.06143v2](https://arxiv.org/abs/2506.06143v2) | 35
**Cautious Optimizers**. Cautious Optimizers: Improving Training with One Line of Code | Liang et al. | 2024 | [2411.16085v4](https://arxiv.org/abs/2411.16085v4) | 26
**Coupled Adam**. Better Embeddings with Coupled Adam | Stollenwerk & Stollenwerk | 2025 | [2502.08441v3](https://arxiv.org/abs/2502.08441v3) | 18
**Cyclical LR**. Cyclical Learning Rates for Training Neural Networks | Smith | 2015 | [1506.01186v6](https://arxiv.org/abs/1506.01186v6) | 10
**D-Adaptation**. Learning-Rate-Free Learning by D-Adaptation | Defazio & Mishchenko | 2023 | [2301.07733v5](https://arxiv.org/abs/2301.07733v5) | 46
**Data Parallelism**. Measuring the Effects of Data Parallelism on Neural Network Training | Shallue et al. | 2018 | [1811.03600v3](https://arxiv.org/abs/1811.03600v3) | 49
**diffGrad**. diffGrad: An Optimization Method for Convolutional Neural Networks | Dubey et al. | 2019 | [1909.11015v4](https://arxiv.org/abs/1909.11015v4) | 12
**Dissecting Adam**. Dissecting Adam: The Sign, Magnitude and Variance of Stochastic Gradients | Balles & Hennig | 2017 | [1705.07774v4](https://arxiv.org/abs/1705.07774v4) | 17
**DMuon**. DMuon: Efficient Distributed Muon Training with Near-Adam Overhead | Chen et al. | 2026 | [2606.27153v1](https://arxiv.org/abs/2606.27153v1) | 17
**DP-Muon**. Spectral Gradient Orthogonalization Improves Differentially Private Training at Scale | Shanmugam et al. | 2026 | [2608.17415v1](https://arxiv.org/abs/2608.17415v1) | 25
**Effective LR**. Your LR Schedule May Not Be Principled: Effective Learning Rate Scheduling in Weight-Normalized Training | Yu et al. | 2026 | [2610.40362v2](https://arxiv.org/abs/2610.40362v2) | 32
**Empirical Optimizer Comparisons**. On Empirical Comparisons of Optimizers for Deep Learning | Choi et al. | 2019 | [1910.05446v3](https://arxiv.org/abs/1910.05446v3) | 27
**ESAM**. Efficient Sharpness-aware Minimization for Improved Training of Neural Networks | Du et al. | 2021 | [2110.03141v2](https://arxiv.org/abs/2110.03141v2) | 18
**FAdam**. FAdam: Adam is a natural gradient optimizer using diagonal empirical Fisher information | Hwang | 2024 | [2405.12807v11](https://arxiv.org/abs/2405.12807v11) | 22
**Farseer**. Predictable Scale: Part II, Farseer: A Refined Scaling Law in Large Language Models | Li et al. | 2025 | [2506.10972v3](https://arxiv.org/abs/2506.10972v3) | 35
**FedAvg**. Communication-Efficient Learning of Deep Networks from Decentralized Data | McMahan et al. | 2016 | [1602.05629v4](https://arxiv.org/abs/1602.05629v4) | 11
**Federated Optimization**. Federated Optimization: Distributed Machine Learning for On-Device Intelligence | Konečný et al. | 2016 | [1610.02527v1](https://arxiv.org/abs/1610.02527v1) | 38
**FedMuon**. FedMuon: Accelerating Federated Learning with Matrix Orthogonalization | Liu et al. | 2025 | [2510.27403v1](https://arxiv.org/abs/2510.27403v1) | 20
**Fixup**. Fixup Initialization: Residual Learning Without Normalization | Zhang et al. | 2019 | [1901.09321v2](https://arxiv.org/abs/1901.09321v2) | 16
**FlashOptim**. FlashOptim: Optimizers for Memory-Efficient Training | Ortiz et al. | 2026 | [2602.23349v2](https://arxiv.org/abs/2602.23349v2) | 15
**GaLore**. GaLore: Memory-Efficient LLM Training by Gradient Low-Rank Projection | Zhao et al. | 2024 | [2403.03507v2](https://arxiv.org/abs/2403.03507v2) | 23
**Gradient Checkpointing**. Training Deep Nets with Sublinear Memory Cost | Chen et al. | 2016 | [1604.06174v2](https://arxiv.org/abs/1604.06174v2) | 12
**Gradient Noise Scale**. An Empirical Model of Large-Batch Training | McCandlish et al. | 2018 | [1812.06162v1](https://arxiv.org/abs/1812.06162v1) | 35
**GradientStabilizer**. GradientStabilizer:Fix the Norm, Not the Gradient | Huang et al. | 2025 | [2502.17055v5](https://arxiv.org/abs/2502.17055v5) | 18
**GradNorm**. GradNorm: Gradient Normalization for Adaptive Loss Balancing in Deep Multitask Networks | Chen et al. | 2017 | [1711.02257v4](https://arxiv.org/abs/1711.02257v4) | 12
**GradPower**. GradPower: Powering Gradients for Faster Language Model Pre-Training | Wang et al. | 2025 | [2505.24275v4](https://arxiv.org/abs/2505.24275v4) | 24
**Grams Optimizer**. Grams: Gradient Descent with Adaptive Momentum Scaling | Cao et al. | 2024 | [2412.17107v3](https://arxiv.org/abs/2412.17107v3) | 31
**GroupNorm**. Group Normalization | Wu & He | 2018 | [1803.08494v3](https://arxiv.org/abs/1803.08494v3) | 10
**HesScale**. Revisiting Scalable Hessian Diagonal Approximations for Applications in Reinforcement Learning | Elsayed et al. | 2024 | [2406.03276v2](https://arxiv.org/abs/2406.03276v2) | 22
**HiMuon**. Hierarchical Muon: Tiled Newton-Schulz Updates for Efficient Muon Optimization | Tang et al. | 2026 | [2606.27216v1](https://arxiv.org/abs/2606.27216v1) | 23
**Hyperband**. Hyperband: A Novel Bandit-Based Approach to Hyperparameter Optimization | Li et al. | 2016 | [1603.06560v4](https://arxiv.org/abs/1603.06560v4) | 52
**K-BFGS**. Practical Quasi-Newton Methods for Training Deep Neural Networks | Goldfarb et al. | 2020 | [2006.08877v3](https://arxiv.org/abs/2006.08877v3) | 23
**K-FAC**. Optimizing Neural Networks with Kronecker-factored Approximate Curvature | Martens & Grosse | 2015 | [1503.05671v7](https://arxiv.org/abs/1503.05671v7) | 58
**KL-SOAP**. SOAP, Muon, and Beyond: Pushing LLM Pretraining Scales | Khona et al. | 2026 | [2607.20548v1](https://arxiv.org/abs/2607.20548v1) | 32
**LAMB**. Large Batch Optimization for Deep Learning: Training BERT in 76 minutes | You et al. | 2019 | [1904.00962v5](https://arxiv.org/abs/1904.00962v5) | 37
**LaProp**. LaProp: Separating Momentum and Adaptivity in Adam | Ziyin et al. | 2020 | [2002.04839v3](https://arxiv.org/abs/2002.04839v3) | 27
**Large Batch Training**. On Large-Batch Training for Deep Learning: Generalization Gap and Sharp Minima | Keskar et al. | 2016 | [1609.04836v2](https://arxiv.org/abs/1609.04836v2) | 16
**LARS**. Large Batch Training of Convolutional Networks | You et al. | 2017 | [1708.03888v3](https://arxiv.org/abs/1708.03888v3) | 8
**LDAdam**. LDAdam: Adaptive Optimization from Low-Dimensional Gradient Statistics | Robert et al. | 2024 | [2410.16103v4](https://arxiv.org/abs/2410.16103v4) | 39
**Linear Scaling**. Accurate, Large Minibatch SGD: Training ImageNet in 1 Hour | Goyal et al. | 2017 | [1706.02677v2](https://arxiv.org/abs/1706.02677v2) | 12
**Lion**. Symbolic Discovery of Optimization Algorithms | Chen et al. | 2023 | [2302.06675v4](https://arxiv.org/abs/2302.06675v4) | 30
**LLM Optimization**. Navigating LLM Valley: From AdamW to Memory-Efficient and Matrix-Based Optimizers | Ranganath | 2026 | [2605.09176v1](https://arxiv.org/abs/2605.09176v1) | 65
**LLM Optimizer Benchmark**. Benchmarking Optimizers for Large Language Model Pretraining | Semenov et al. | 2025 | [2509.01440v1](https://arxiv.org/abs/2509.01440v1) | 73
**LOMO**. Full Parameter Fine-tuning for Large Language Models with Limited Resources | Lv et al. | 2023 | [2306.09782v2](https://arxiv.org/abs/2306.09782v2) | 12
**Lookahead**. Lookahead Optimizer: k steps forward, 1 step back | Zhang et al. | 2019 | [1907.08610v2](https://arxiv.org/abs/1907.08610v2) | 19
**Lookbehind-SAM**. Lookbehind-SAM: k steps back, 1 step forward | Mordido et al. | 2023 | [2307.16704v3](https://arxiv.org/abs/2307.16704v3) | 20
**LR Warmup**. Why Warmup the Learning Rate? Underlying Mechanisms and Improvements | Kalra & Barkeshli | 2024 | [2406.09405v2](https://arxiv.org/abs/2406.09405v2) | 42
**MADGRAD**. Adaptivity without Compromise: A Momentumized, Adaptive, Dual Averaged Gradient Method for Stochastic Optimization | Defazio & Jelassi | 2021 | [2101.11075v3](https://arxiv.org/abs/2101.11075v3) | 33
**MARS**. MARS: Unleashing the Power of Variance Reduction for Training Large Models | Yuan et al. | 2024 | [2411.10438v4](https://arxiv.org/abs/2411.10438v4) | 35
**Matrix AdaGrad**. Matrix AdaGrad: Row-wise and Column-wise Adaptive Subgradient Methods | Zhang et al. | 2026 | [2609.21815v2](https://arxiv.org/abs/2609.21815v2) | 27
**MeZO**. Fine-Tuning Language Models with Just Forward Passes | Malladi et al. | 2023 | [2305.17333v3](https://arxiv.org/abs/2305.17333v3) | 38
**MicroAdam**. MicroAdam: Accurate Adaptive Optimization with Low Space Overhead and Provable Convergence | Modoranu et al. | 2024 | [2405.15593v2](https://arxiv.org/abs/2405.15593v2) | 36
**MoMo Optimizer**. MoMo: Momentum Models for Adaptive Learning Rates | Schaipp et al. | 2023 | [2305.07583v3](https://arxiv.org/abs/2305.07583v3) | 30
**Muon Budget Benchmark**. When Does Muon Actually Win? A Paired Data-, Time-, and Tuning-Budget Benchmark | Akhtar et al. | 2026 | [2610.21555v1](https://arxiv.org/abs/2610.21555v1) | 15
**Muon Convolutions**. Muon Is Theoretically Wrong For Convolutions, But Empirically Effective | Boissin et al. | 2026 | [2610.07103v1](https://arxiv.org/abs/2610.07103v1) | 24
**Muon Efficiency**. Practical Efficiency of Muon for Pretraining | AI et al. | 2025 | [2505.02222v4](https://arxiv.org/abs/2505.02222v4) | 26
**Muon Scaling**. Muon is Scalable for LLM Training | Liu et al. | 2025 | [2502.16982v1](https://arxiv.org/abs/2502.16982v1) | 19
**Muon Spectral Shaping**. Does Muon Need Fine-Grained Spectral Shaping? | Chaitanya et al. | 2026 | [2610.07497v1](https://arxiv.org/abs/2610.07497v1) | 49
**MuonIO**. MuonIO: Principled Norm-Aware Descent for Embedding Tables and Language Model Heads | Ma et al. | 2026 | [2610.02705v1](https://arxiv.org/abs/2610.02705v1) | 15
**Muon²**. Muon\$^2\$: Boosting Muon via Adaptive Second-Moment Preconditioning | Liu et al. | 2026 | [2604.09967v3](https://arxiv.org/abs/2604.09967v3) | 21
**Neural Optimizer Search**. Neural Optimizer Search with Reinforcement Learning | Bello et al. | 2017 | [1709.07417v2](https://arxiv.org/abs/1709.07417v2) | 12
**NLP Optimizers**. Should I try multiple optimizers when fine-tuning pre-trained Transformers for NLP tasks? Should I tune their hyperparameters? | Gkouti et al. | 2024 | [2402.06948v1](https://arxiv.org/abs/2402.06948v1) | 20
**Nonconvex Adaptive Gradients**. On the Convergence of Adaptive Gradient Methods for Nonconvex Optimization | Zhou et al. | 2018 | [1808.05671v4](https://arxiv.org/abs/1808.05671v4) | 25
**NovoGrad**. Stochastic Gradient Methods with Layer-wise Adaptive Moments for Training of Deep Networks | Ginsburg et al. | 2019 | [1905.11286v3](https://arxiv.org/abs/1905.11286v3) | 7
**OmniOpt**. OmniOpt: Taxonomy, Geometry, and Benchmarking of Modern Optimizers | Li et al. | 2026 | [2607.04033v1](https://arxiv.org/abs/2607.04033v1) | 91
**Optimal LR Schedules**. Optimal Learning Rate Schedules under Functional Scaling Laws: Power Decay and Warmup-Stable-Decay | Li et al. | 2026 | [2602.06797v3](https://arxiv.org/abs/2602.06797v3) | 45
**Optimization Methods Survey**. Evolution of Optimization Methods: Algorithms, Scenarios, and Evaluations | Zhang et al. | 2026 | [2604.12968v1](https://arxiv.org/abs/2604.12968v1) | 72
**Optimizer Benchmark**. Descending through a Crowded Valley - Benchmarking Deep Learning Optimizers | Schmidt et al. | 2020 | [2007.01547v6](https://arxiv.org/abs/2007.01547v6) | 37
**Optimizer Comparison**. A Comparison of Optimization Algorithms for Deep Learning | Soydaner | 2020 | [2007.14166v1](https://arxiv.org/abs/2007.14166v1) | 26
**Optimizer Memory Schedules**. Optimizer Memory Schedules for Outscaling the Overtraining Axis | Everett & Qiu | 2026 | [2609.04577v1](https://arxiv.org/abs/2609.04577v1) | 69
**Overshoot Optimizer**. Overshoot: Taking advantage of future gradients in momentum-based stochastic optimization | Kopal et al. | 2025 | [2501.09556v1](https://arxiv.org/abs/2501.09556v1) | 10
**PoLoRA**. PoLoRA: A Preconditioned Orthogonalized LoRA Optimizer | Ghosh et al. | 2026 | [2607.17620v1](https://arxiv.org/abs/2607.17620v1) | 27
**PowerSGD**. PowerSGD: Practical Low-Rank Gradient Compression for Distributed Optimization | Vogels et al. | 2019 | [1905.13727v3](https://arxiv.org/abs/1905.13727v3) | 23
**Practical Bayesian Optimization**. Practical Bayesian Optimization of Machine Learning Algorithms | Snoek et al. | 2012 | [1206.2944v2](https://arxiv.org/abs/1206.2944v2) | 12
**Prodigy**. Prodigy: An Expeditiously Adaptive Parameter-Free Learner | Mishchenko & Defazio | 2023 | [2306.06101v4](https://arxiv.org/abs/2306.06101v4) | 27
**QHAdam**. Quasi-hyperbolic momentum and Adam for deep learning | Ma & Yarats | 2018 | [1810.06801v4](https://arxiv.org/abs/1810.06801v4) | 38
**Quantized Muon**. Effective Quantization of Muon Optimizer States | Gupta et al. | 2025 | [2509.23106v3](https://arxiv.org/abs/2509.23106v3) | 16
**RAdam**. On the Variance of the Adaptive Learning Rate and Beyond | Liu et al. | 2019 | [1908.03265v4](https://arxiv.org/abs/1908.03265v4) | 14
**RMSNorm**. Root Mean Square Layer Normalization | Zhang & Sennrich | 2019 | [1910.07467v1](https://arxiv.org/abs/1910.07467v1) | 14
**SAM**. Sharpness-Aware Minimization for Efficiently Improving Generalization | Foret et al. | 2020 | [2010.01412v3](https://arxiv.org/abs/2010.01412v3) | 20
**SASSHA**. SASSHA: Sharpness-aware Adaptive Second-order Optimization with Stable Hessian Approximation | Shin et al. | 2025 | [2502.18153v2](https://arxiv.org/abs/2502.18153v2) | 27
**SCAFFOLD**. SCAFFOLD: Stochastic Controlled Averaging for Federated Learning | Karimireddy et al. | 2019 | [1910.06378v4](https://arxiv.org/abs/1910.06378v4) | 41
**Schedule-Free**. The Road Less Scheduled | Defazio et al. | 2024 | [2405.15682v4](https://arxiv.org/abs/2405.15682v4) | 35
**SGD Overview**. An overview of gradient descent optimization algorithms | Ruder | 2016 | [1609.04747v2](https://arxiv.org/abs/1609.04747v2) | 14
**SGD-SaI**. No More Adam: Learning Rate Scaling at Initialization is All You Need | Xu et al. | 2024 | [2412.11768v2](https://arxiv.org/abs/2412.11768v2) | 20
**SGDR**. SGDR: Stochastic Gradient Descent with Warm Restarts | Loshchilov & Hutter | 2016 | [1608.03983v5](https://arxiv.org/abs/1608.03983v5) | 16
**Shampoo**. Shampoo: Preconditioned Stochastic Tensor Optimization | Gupta et al. | 2018 | [1802.09568v2](https://arxiv.org/abs/1802.09568v2) | 21
**SketchySGD**. SketchySGD: Reliable Stochastic Optimization via Randomized Curvature Estimates | Frangella et al. | 2022 | [2211.08597v5](https://arxiv.org/abs/2211.08597v5) | 65
**SlowMo**. SlowMo: Improving Communication-Efficient Distributed SGD with Slow Momentum | Wang et al. | 2019 | [1910.00643v2](https://arxiv.org/abs/1910.00643v2) | 27
**SOAP**. SOAP: Improving and Stabilizing Shampoo using Adam | Vyas et al. | 2024 | [2409.11321v2](https://arxiv.org/abs/2409.11321v2) | 20
**Sophia**. Sophia: A Scalable Stochastic Second-order Optimizer for Language Model Pre-training | Liu et al. | 2023 | [2305.14342v4](https://arxiv.org/abs/2305.14342v4) | 32
**SPAM Optimizer**. SPAM: Spike-Aware Adam with Momentum Reset for Stable LLM Training | Huang et al. | 2025 | [2501.06842v2](https://arxiv.org/abs/2501.06842v2) | 21
**Sparse MeZO**. Sparse MeZO: Less Parameters for Better Performance in Zeroth-Order LLM Fine-Tuning | Liu et al. | 2024 | [2402.15751v2](https://arxiv.org/abs/2402.15751v2) | 24
**Spectral Allocation**. Spectral Allocation: Why Muon Outperforms Adam, and How to Improve Muon | Wu et al. | 2026 | [2608.25990v1](https://arxiv.org/abs/2608.25990v1) | 34
**Spectrally Targeted Muon**. Spectrally Targeted Muon | Goyal & Ramkumar | 2026 | [2610.10965v1](https://arxiv.org/abs/2610.10965v1) | 9
**SPlus Optimizer**. A Stable Whitening Optimizer for Efficient Neural Network Training | Frans et al. | 2025 | [2506.07254v3](https://arxiv.org/abs/2506.07254v3) | 25
**Step Law**. Predictable Scale: Part I, Step Law -- Optimal Hyperparameter Scaling Law in Large Language Model Pretraining | Li et al. | 2025 | [2503.04715v7](https://arxiv.org/abs/2503.04715v7) | 28
**Stochastic Optimizer Adaptivity**. On the Adaptivity of Stochastic Gradient-Based Optimization | Lei & Jordan | 2019 | [1904.04480v3](https://arxiv.org/abs/1904.04480v3) | 54
**Super-Convergence**. Super-Convergence: Very Fast Training of Neural Networks Using Large Learning Rates | Smith & Topin | 2017 | [1708.07120v3](https://arxiv.org/abs/1708.07120v3) | 18
**SWAN Optimizer**. SWAN: SGD with Normalization and Whitening Enables Stateless LLM Training | Ma et al. | 2024 | [2412.13148v3](https://arxiv.org/abs/2412.13148v3) | 38
**Tabular Optimizers**. Benchmarking Optimizers for MLPs in Tabular Deep Learning | Gorishniy et al. | 2026 | [2604.15297v2](https://arxiv.org/abs/2604.15297v2) | 18
**Trainability Boundary**. The boundary of neural network trainability is fractal | Sohl-Dickstein | 2024 | [2402.06184v1](https://arxiv.org/abs/2402.06184v1) | 4
**Training Hyperparameters**. A disciplined approach to neural network hyper-parameters: Part 1 -- learning rate, batch size, momentum, and weight decay | Smith | 2018 | [1803.09820v2](https://arxiv.org/abs/1803.09820v2) | 21
**WSD Dynamics**. Universal Dynamics of Warmup Stable Decay: understanding WSD beyond Transformers | Belloni et al. | 2026 | [2601.09000v1](https://arxiv.org/abs/2601.09000v1) | 11
**WSM**. WSM: Decay-Free Learning Rate Schedule via Checkpoint Merging for LLM Pre-training | Tian et al. | 2025 | [2507.17634v2](https://arxiv.org/abs/2507.17634v2) | 29
**WSqD**. WSqD: A Horizon-Free Learning Rate Schedule for Large Model Training | Ma & Chen | 2026 | [2607.10959v1](https://arxiv.org/abs/2607.10959v1) | 27
**ZO2**. ZO2: Scalable Zeroth-Order Fine-Tuning for Extremely Large Language Models with Limited GPU Memory | Wang et al. | 2025 | [2503.12668v1](https://arxiv.org/abs/2503.12668v1) | 14
**μTransfer**. Tensor Programs V: Tuning Large Neural Networks via Zero-Shot Hyperparameter Transfer | Yang et al. | 2022 | [2203.03466v2](https://arxiv.org/abs/2203.03466v2) | 48

## Поиск и RAG

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**Adaptive Chunking**. Adaptive Chunking: Optimizing Chunking-Method Selection for RAG | Júnior et al. | 2026 | [2603.25333v1](https://arxiv.org/abs/2603.25333v1) | 17
**Adaptive Hybrid Retrieval**. Exact Adaptive Hybrid Retrieval Without Fixed Top-L Cutoffs | Zhang | 2026 | [2608.07152v1](https://arxiv.org/abs/2608.07152v1) | 10
**Adaptive-RAG**. Adaptive-RAG: Learning to Adapt Retrieval-Augmented Large Language Models through Question Complexity | Jeong et al. | 2024 | [2403.14403v2](https://arxiv.org/abs/2403.14403v2) | 15
**ALCE**. Enabling Large Language Models to Generate Text with Citations | Gao et al. | 2023 | [2305.14627v2](https://arxiv.org/abs/2305.14627v2) | 24
**ANCE**. Approximate Nearest Neighbor Negative Contrastive Learning for Dense Text Retrieval | Xiong et al. | 2020 | [2007.00808v2](https://arxiv.org/abs/2007.00808v2) | 16
**Atlas**. Atlas: Few-shot Learning with Retrieval Augmented Language Models | Izacard et al. | 2022 | [2208.03299v3](https://arxiv.org/abs/2208.03299v3) | 33
**BEIR**. BEIR: A Heterogenous Benchmark for Zero-shot Evaluation of Information Retrieval Models | Thakur et al. | 2021 | [2104.08663v4](https://arxiv.org/abs/2104.08663v4) | 24
**BERT Reranker**. Passage Re-ranking with BERT | Nogueira & Cho | 2019 | [1901.04085v5](https://arxiv.org/abs/1901.04085v5) | 5
**BGE**. C-Pack: Packed Resources For General Chinese Embeddings | Xiao et al. | 2023 | [2309.07597v5](https://arxiv.org/abs/2309.07597v5) | 9
**BGE-M3**. M3-Embedding: Multi-Linguality, Multi-Functionality, Multi-Granularity Text Embeddings Through Self-Knowledge Distillation | Chen et al. | 2024 | [2402.03216v5](https://arxiv.org/abs/2402.03216v5) | 18
**Blended RAG**. Blended RAG: Improving RAG (Retriever-Augmented Generation) Accuracy with Semantic Search and Hybrid Query-Based Retrievers | Sawarkar et al. | 2024 | [2404.07220v2](https://arxiv.org/abs/2404.07220v2) | 7
**ChunkRAG**. ChunkRAG: Novel LLM-Chunk Filtering Method for RAG Systems | Singh et al. | 2024 | [2410.19572v5](https://arxiv.org/abs/2410.19572v5) | 10
**ColBERT**. ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT | Khattab & Zaharia | 2020 | [2004.12832v2](https://arxiv.org/abs/2004.12832v2) | 10
**ColBERTv2**. ColBERTv2: Effective and Efficient Retrieval via Lightweight Late Interaction | Santhanam et al. | 2021 | [2112.01488v3](https://arxiv.org/abs/2112.01488v3) | 20
**Contriever**. Unsupervised Dense Information Retrieval with Contrastive Learning | Izacard et al. | 2021 | [2112.09118v4](https://arxiv.org/abs/2112.09118v4) | 21
**CRAG**. Corrective Retrieval Augmented Generation | Yan et al. | 2024 | [2401.15884v3](https://arxiv.org/abs/2401.15884v3) | 16
**CRAG Benchmark**. CRAG -- Comprehensive RAG Benchmark | Yang et al. | 2024 | [2406.04744v2](https://arxiv.org/abs/2406.04744v2) | 20
**DAT**. DAT: Dynamic Alpha Tuning for Hybrid Retrieval in Retrieval-Augmented Generation | Hsu et al. | 2025 | [2503.23013v2](https://arxiv.org/abs/2503.23013v2) | 18
**Dense X Retrieval**. Dense X Retrieval: What Retrieval Granularity Should We Use? | Chen et al. | 2023 | [2312.06648v3](https://arxiv.org/abs/2312.06648v3) | 19
**DPR**. Dense Passage Retrieval for Open-Domain Question Answering | Karpukhin et al. | 2020 | [2004.04906v3](https://arxiv.org/abs/2004.04906v3) | 13
**DR-RAG**. DR-RAG: Applying Dynamic Document Relevance to Retrieval-Augmented Generation for Question-Answering | Hei et al. | 2024 | [2406.07348v3](https://arxiv.org/abs/2406.07348v3) | 17
**E5**. Text Embeddings by Weakly-Supervised Contrastive Pre-training | Wang et al. | 2022 | [2212.03533v2](https://arxiv.org/abs/2212.03533v2) | 17
**E5-Mistral**. Improving Text Embeddings with Large Language Models | Wang et al. | 2023 | [2401.00368v3](https://arxiv.org/abs/2401.00368v3) | 20
**EmbeddingGemma**. EmbeddingGemma: Powerful and Lightweight Text Representations | Vera et al. | 2025 | [2509.20354v3](https://arxiv.org/abs/2509.20354v3) | 18
**FAISS**. The Faiss library | Douze et al. | 2024 | [2401.08281v4](https://arxiv.org/abs/2401.08281v4) | 25
**FiD**. Leveraging Passage Retrieval with Generative Models for Open Domain Question Answering | Izacard & Grave | 2020 | [2007.01282v2](https://arxiv.org/abs/2007.01282v2) | 6
**FLARE**. Active Retrieval Augmented Generation | Jiang et al. | 2023 | [2305.06983v2](https://arxiv.org/abs/2305.06983v2) | 24
**Fusion Tax**. The Fusion Tax: A Diagnostic Analysis of When Hybrid Retrieval Hurts | Chauhan & Agarwal | 2026 | [2610.30612v1](https://arxiv.org/abs/2610.30612v1) | 18
**GraphRAG**. From Local to Global: A Graph RAG Approach to Query-Focused Summarization | Edge et al. | 2024 | [2404.16130v2](https://arxiv.org/abs/2404.16130v2) | 26
**HNSW**. Efficient and robust approximate nearest neighbor search using Hierarchical Navigable Small World graphs | Malkov & Yashunin | 2016 | [1603.09320v4](https://arxiv.org/abs/1603.09320v4) | 13
**Hybrid Long RAG**. Uncertainty-Aware Hybrid Retrieval for Long-Document RAG | Jung & Wang | 2026 | [2606.13550v1](https://arxiv.org/abs/2606.13550v1) | 16
**Hybrid Retrieval Budget**. Top-K Is Not a Budget for Hybrid Retrieval | Zhang | 2026 | [2609.15143v1](https://arxiv.org/abs/2609.15143v1) | 5
**HyDE**. Precise Zero-Shot Dense Retrieval without Relevance Labels | Gao et al. | 2022 | [2212.10496v1](https://arxiv.org/abs/2212.10496v1) | 11
**HyPA-RAG**. HyPA-RAG: A Hybrid Parameter Adaptive Retrieval-Augmented Generation System for AI Legal and Policy Applications | Kalra et al. | 2024 | [2409.09046v2](https://arxiv.org/abs/2409.09046v2) | 19
**InPars**. InPars: Data Augmentation for Information Retrieval using Large Language Models | Bonifacio et al. | 2022 | [2202.05144v1](https://arxiv.org/abs/2202.05144v1) | 15
**Intent-Aware Retrieval**. Efficient RAG with Intent-Aware Retrieval and Semantics-Preserving Chunking | Puspitasari et al. | 2026 | [2606.01240v1](https://arxiv.org/abs/2606.01240v1) | 14
**IRCoT**. Interleaving Retrieval with Chain-of-Thought Reasoning for Knowledge-Intensive Multi-Step Questions | Trivedi et al. | 2022 | [2212.10509v2](https://arxiv.org/abs/2212.10509v2) | 22
**Late Chunking**. Late Chunking: Contextual Chunk Embeddings Using Long-Context Embedding Models | Günther et al. | 2024 | [2409.04701v3](https://arxiv.org/abs/2409.04701v3) | 14
**Light Hybrid Retrievers**. A Study on the Efficiency and Generalization of Light Hybrid Retrievers | Luo et al. | 2022 | [2210.01371v2](https://arxiv.org/abs/2210.01371v2) | 8
**LightRAG**. LightRAG: Simple and Fast Retrieval-Augmented Generation | Guo et al. | 2024 | [2410.05779v3](https://arxiv.org/abs/2410.05779v3) | 16
**LiveRAG**. Evaluating Hybrid Retrieval Augmented Generation using Dynamic Test Sets: LiveRAG Challenge | Fensore et al. | 2025 | [2506.22644v1](https://arxiv.org/abs/2506.22644v1) | 4
**LLM2Vec**. LLM2Vec: Large Language Models Are Secretly Powerful Text Encoders | BehnamGhader et al. | 2024 | [2404.05961v2](https://arxiv.org/abs/2404.05961v2) | 28
**Lost in the Middle**. Lost in the Middle: How Language Models Use Long Contexts | Liu et al. | 2023 | [2307.03172v3](https://arxiv.org/abs/2307.03172v3) | 18
**MTEB**. MTEB: Massive Text Embedding Benchmark | Muennighoff et al. | 2022 | [2210.07316v3](https://arxiv.org/abs/2210.07316v3) | 24
**Multi-Hop Filtering**. Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It | Kumar | 2026 | [2608.00585v1](https://arxiv.org/abs/2608.00585v1) | 9
**Multilingual E5**. Multilingual E5 Text Embeddings: A Technical Report | Wang et al. | 2024 | [2402.05672v1](https://arxiv.org/abs/2402.05672v1) | 6
**MuSiQue**. MuSiQue: Multihop Questions via Single-hop Question Composition | Trivedi et al. | 2021 | [2108.00573v3](https://arxiv.org/abs/2108.00573v3) | 18
**ORQA**. Latent Retrieval for Weakly Supervised Open Domain Question Answering | Lee et al. | 2019 | [1906.00300v3](https://arxiv.org/abs/1906.00300v3) | 11
**QMSum**. QMSum: A New Benchmark for Query-based Multi-domain Meeting Summarization | Zhong et al. | 2021 | [2104.05938v1](https://arxiv.org/abs/2104.05938v1) | 17
**Query Rewrite**. Query Rewriting for Retrieval-Augmented Large Language Models | Ma et al. | 2023 | [2305.14283v3](https://arxiv.org/abs/2305.14283v3) | 13
**Query2doc**. Query2doc: Query Expansion with Large Language Models | Wang et al. | 2023 | [2303.07678v2](https://arxiv.org/abs/2303.07678v2) | 10
**Qwen3 Embedding**. Qwen3 Embedding: Advancing Text Embedding and Reranking Through Foundation Models | Zhang et al. | 2025 | [2506.05176v3](https://arxiv.org/abs/2506.05176v3) | 14
**R1-Searcher**. R1-Searcher: Incentivizing the Search Capability in LLMs via Reinforcement Learning | Song et al. | 2025 | [2503.05592v2](https://arxiv.org/abs/2503.05592v2) | 17
**RAFT**. RAFT: Adapting Language Model to Domain Specific RAG | Zhang et al. | 2024 | [2403.10131v2](https://arxiv.org/abs/2403.10131v2) | 12
**RAG**. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks | Lewis et al. | 2020 | [2005.11401v4](https://arxiv.org/abs/2005.11401v4) | 19
**RAG Architectures**. Chunking, Retrieval, and Re-ranking: An Empirical Evaluation of RAG Architectures for Policy Document Question Answering | Maharjan & Yadav | 2026 | [2601.15457v1](https://arxiv.org/abs/2601.15457v1) | 5
**RAG Best Practices**. Searching for Best Practices in Retrieval-Augmented Generation | Wang et al. | 2024 | [2407.01219v1](https://arxiv.org/abs/2407.01219v1) | 22
**RAG Evaluation**. Evaluation of Retrieval-Augmented Generation: A Survey | Yu et al. | 2024 | [2405.07437v2](https://arxiv.org/abs/2405.07437v2) | 21
**RAG for LLMs**. A Survey on Retrieval-Augmented Text Generation for Large Language Models | Huang & Huang | 2024 | [2404.10981v2](https://arxiv.org/abs/2404.10981v2) | 37
**RAG Survey**. Retrieval-Augmented Generation for Large Language Models: A Survey | Gao et al. | 2023 | [2312.10997v5](https://arxiv.org/abs/2312.10997v5) | 21
**RAG vs Long Context**. Retrieval Augmented Generation or Long-Context LLMs? A Comprehensive Study and Hybrid Approach | Li et al. | 2024 | [2407.16833v2](https://arxiv.org/abs/2407.16833v2) | 13
**RAG-Fusion**. RAG-Fusion: a New Take on Retrieval-Augmented Generation | Rackauckas | 2024 | [2402.03367v2](https://arxiv.org/abs/2402.03367v2) | 8
**RAGAS**. Ragas: Automated Evaluation of Retrieval Augmented Generation | Es et al. | 2023 | [2309.15217v2](https://arxiv.org/abs/2309.15217v2) | 8
**RAGChecker**. RAGChecker: A Fine-grained Framework for Diagnosing Retrieval-Augmented Generation | Ru et al. | 2024 | [2408.08067v2](https://arxiv.org/abs/2408.08067v2) | 27
**RAPTOR**. RAPTOR: Recursive Abstractive Processing for Tree-Organized Retrieval | Sarthi et al. | 2024 | [2401.18059v1](https://arxiv.org/abs/2401.18059v1) | 23
**REALM**. REALM: Retrieval-Augmented Language Model Pre-Training | Guu et al. | 2020 | [2002.08909v1](https://arxiv.org/abs/2002.08909v1) | 12
**REPLUG**. REPLUG: Retrieval-Augmented Black-Box Language Models | Shi et al. | 2023 | [2301.12652v4](https://arxiv.org/abs/2301.12652v4) | 12
**ReSearch LLM**. ReSearch: Learning to Reason with Search for LLMs via Reinforcement Learning | Chen et al. | 2025 | [2503.19470v3](https://arxiv.org/abs/2503.19470v3) | 14
**Retriever Evaluation**. A Systematic Multi-Domain Evaluation of Document Retrievers | Velev & Spitz | 2026 | [2609.29455v1](https://arxiv.org/abs/2609.29455v1) | 21
**Retriever vs Chunk Context**. Upgrade the Retriever First: What an LLM Call per Chunk Buys in RAG | Mangla | 2026 | [2603.23533v4](https://arxiv.org/abs/2603.23533v4) | 29
**RETRO**. Improving language models by retrieving from trillions of tokens | Borgeaud et al. | 2021 | [2112.04426v3](https://arxiv.org/abs/2112.04426v3) | 43
**Robust RAG**. Certifiably Robust RAG against Retrieval Corruption | Xiang et al. | 2024 | [2405.15556v2](https://arxiv.org/abs/2405.15556v2) | 19
**SAGE**. SAGE: A Framework of Precise Retrieval for RAG | Zhang et al. | 2025 | [2503.01713v3](https://arxiv.org/abs/2503.01713v3) | 14
**Scientific Hybrid Retrieval**. Sparse Meets Dense: A Hybrid Approach to Enhance Scientific Document Retrieval | Mandikal & Mooney | 2024 | [2401.04055v1](https://arxiv.org/abs/2401.04055v1) | 8
**SciRet**. SciRet: A Compute-Aware Empirical Study of Retrieval and Reranking for Scientific RAG | Apurba et al. | 2026 | [2608.03860v1](https://arxiv.org/abs/2608.03860v1) | 6
**Search-R1**. Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning | Jin et al. | 2025 | [2503.09516v5](https://arxiv.org/abs/2503.09516v5) | 31
**Self-RAG**. Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection | Asai et al. | 2023 | [2310.11511v1](https://arxiv.org/abs/2310.11511v1) | 30
**Sentence-BERT**. Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks | Reimers & Gurevych | 2019 | [1908.10084v1](https://arxiv.org/abs/1908.10084v1) | 11
**SimCSE**. SimCSE: Simple Contrastive Learning of Sentence Embeddings | Gao et al. | 2021 | [2104.08821v4](https://arxiv.org/abs/2104.08821v4) | 17
**SmartChunk**. SmartChunk Retrieval: Query-Aware Chunk Compression with Planning for Efficient Document RAG | Zhang et al. | 2025 | [2602.22225v1](https://arxiv.org/abs/2602.22225v1) | 26
**SPLADE**. SPLADE: Sparse Lexical and Expansion Model for First Stage Ranking | Formal et al. | 2021 | [2107.05720v1](https://arxiv.org/abs/2107.05720v1) | 5
**SPLADE v2**. SPLADE v2: Sparse Lexical and Expansion Model for Information Retrieval | Formal et al. | 2021 | [2109.10086v1](https://arxiv.org/abs/2109.10086v1) | 6
**SQuAD**. SQuAD: 100,000+ Questions for Machine Comprehension of Text | Rajpurkar et al. | 2016 | [1606.05250v3](https://arxiv.org/abs/1606.05250v3) | 10
**Structured RAG**. SRAG: RAG with Structured Data Improves Vector Retrieval | Shah et al. | 2026 | [2603.26670v1](https://arxiv.org/abs/2603.26670v1) | 9
**ZeroSearch**. ZeroSearch: Incentivize the Search Capability of LLMs without Searching | Sun et al. | 2025 | [2505.04588v3](https://arxiv.org/abs/2505.04588v3) | 17

## Компьютерное зрение

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**3D Gaussian Splatting**. 3D Gaussian Splatting for Real-Time Radiance Field Rendering | Kerbl et al. | 2023 | [2308.04079v1](https://arxiv.org/abs/2308.04079v1) | 14
**Adversarial Examples**. Explaining and Harnessing Adversarial Examples | Goodfellow et al. | 2014 | [1412.6572v3](https://arxiv.org/abs/1412.6572v3) | 11
**AugMix**. AugMix: A Simple Data Processing Method to Improve Robustness and Uncertainty | Hendrycks et al. | 2019 | [1912.02781v2](https://arxiv.org/abs/1912.02781v2) | 15
**AutoAugment**. AutoAugment: Learning Augmentation Policies from Data | Cubuk et al. | 2018 | [1805.09501v3](https://arxiv.org/abs/1805.09501v3) | 14
**Bag of Tricks**. Bag of Tricks for Image Classification with Convolutional Neural Networks | He et al. | 2018 | [1812.01187v2](https://arxiv.org/abs/1812.01187v2) | 10
**Barlow Twins**. Barlow Twins: Self-Supervised Learning via Redundancy Reduction | Zbontar et al. | 2021 | [2103.03230v3](https://arxiv.org/abs/2103.03230v3) | 13
**BYOL**. Bootstrap your own latent: A new approach to self-supervised Learning | Grill et al. | 2020 | [2006.07733v3](https://arxiv.org/abs/2006.07733v3) | 35
**CBAM**. CBAM: Convolutional Block Attention Module | Woo et al. | 2018 | [1807.06521v2](https://arxiv.org/abs/1807.06521v2) | 17
**CogView**. CogView: Mastering Text-to-Image Generation via Transformers | Ding et al. | 2021 | [2105.13290v3](https://arxiv.org/abs/2105.13290v3) | 21
**ConvNeXt**. A ConvNet for the 2020s | Liu et al. | 2022 | [2201.03545v2](https://arxiv.org/abs/2201.03545v2) | 15
**ConvNeXt V2**. ConvNeXt V2: Co-designing and Scaling ConvNets with Masked Autoencoders | Woo et al. | 2023 | [2301.00808v1](https://arxiv.org/abs/2301.00808v1) | 15
**CPC**. Representation Learning with Contrastive Predictive Coding | Oord et al. | 2018 | [1807.03748v2](https://arxiv.org/abs/1807.03748v2) | 13
**CutMix**. CutMix: Regularization Strategy to Train Strong Classifiers with Localizable Features | Yun et al. | 2019 | [1905.04899v2](https://arxiv.org/abs/1905.04899v2) | 14
**DeepLabv3**. Rethinking Atrous Convolution for Semantic Image Segmentation | Chen et al. | 2017 | [1706.05587v3](https://arxiv.org/abs/1706.05587v3) | 14
**DeepLabv3+**. Encoder-Decoder with Atrous Separable Convolution for Semantic Image Segmentation | Chen et al. | 2018 | [1802.02611v3](https://arxiv.org/abs/1802.02611v3) | 18
**Deformable DETR**. Deformable DETR: Deformable Transformers for End-to-End Object Detection | Zhu et al. | 2020 | [2010.04159v4](https://arxiv.org/abs/2010.04159v4) | 16
**DeiT**. Training data-efficient image transformers & distillation through attention | Touvron et al. | 2020 | [2012.12877v2](https://arxiv.org/abs/2012.12877v2) | 22
**DenseNet**. Densely Connected Convolutional Networks | Huang et al. | 2016 | [1608.06993v5](https://arxiv.org/abs/1608.06993v5) | 9
**DepthFM**. DepthFM: Fast Monocular Depth Estimation with Flow Matching | Gui et al. | 2024 | [2403.13788v2](https://arxiv.org/abs/2403.13788v2) | 21
**DETR**. End-to-End Object Detection with Transformers | Carion et al. | 2020 | [2005.12872v3](https://arxiv.org/abs/2005.12872v3) | 26
**Dilated Convolutions**. Multi-Scale Context Aggregation by Dilated Convolutions | Yu & Koltun | 2015 | [1511.07122v3](https://arxiv.org/abs/1511.07122v3) | 13
**DINO**. Emerging Properties in Self-Supervised Vision Transformers | Caron et al. | 2021 | [2104.14294v2](https://arxiv.org/abs/2104.14294v2) | 21
**DINO Detector**. DINO: DETR with Improved DeNoising Anchor Boxes for End-to-End Object Detection | Zhang et al. | 2022 | [2203.03605v4](https://arxiv.org/abs/2203.03605v4) | 23
**DINOv2**. DINOv2: Learning Robust Visual Features without Supervision | Oquab et al. | 2023 | [2304.07193v2](https://arxiv.org/abs/2304.07193v2) | 32
**EfficientNet**. EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks | Tan & Le | 2019 | [1905.11946v5](https://arxiv.org/abs/1905.11946v5) | 11
**EfficientNetV2**. EfficientNetV2: Smaller Models and Faster Training | Tan & Le | 2021 | [2104.00298v3](https://arxiv.org/abs/2104.00298v3) | 11
**EfficientViT**. EfficientViT: Multi-Scale Linear Attention for High-Resolution Dense Prediction | Cai et al. | 2022 | [2205.14756v6](https://arxiv.org/abs/2205.14756v6) | 12
**Faster R-CNN**. Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks | Ren et al. | 2015 | [1506.01497v3](https://arxiv.org/abs/1506.01497v3) | 14
**FCN**. Fully Convolutional Networks for Semantic Segmentation | Long et al. | 2014 | [1411.4038v2](https://arxiv.org/abs/1411.4038v2) | 10
**Focal Loss**. Focal Loss for Dense Object Detection | Lin et al. | 2017 | [1708.02002v2](https://arxiv.org/abs/1708.02002v2) | 10
**FPN**. Feature Pyramid Networks for Object Detection | Lin et al. | 2016 | [1612.03144v2](https://arxiv.org/abs/1612.03144v2) | 10
**GoogLeNet**. Going Deeper with Convolutions | Szegedy et al. | 2014 | [1409.4842v1](https://arxiv.org/abs/1409.4842v1) | 12
**Inception v3**. Rethinking the Inception Architecture for Computer Vision | Szegedy et al. | 2015 | [1512.00567v3](https://arxiv.org/abs/1512.00567v3) | 10
**Inception-ResNet**. Inception-v4, Inception-ResNet and the Impact of Residual Connections on Learning | Szegedy et al. | 2016 | [1602.07261v2](https://arxiv.org/abs/1602.07261v2) | 12
**MAE**. Masked Autoencoders Are Scalable Vision Learners | He et al. | 2021 | [2111.06377v3](https://arxiv.org/abs/2111.06377v3) | 14
**MAR**. Autoregressive Image Generation without Vector Quantization | Li et al. | 2024 | [2406.11838v3](https://arxiv.org/abs/2406.11838v3) | 16
**Mask R-CNN**. Mask R-CNN | He et al. | 2017 | [1703.06870v3](https://arxiv.org/abs/1703.06870v3) | 12
**MaskGIT**. MaskGIT: Masked Generative Image Transformer | Chang et al. | 2022 | [2202.04200v1](https://arxiv.org/abs/2202.04200v1) | 23
**MixConv**. MixConv: Mixed Depthwise Convolutional Kernels | Tan & Le | 2019 | [1907.09595v3](https://arxiv.org/abs/1907.09595v3) | 13
**Mixup**. mixup: Beyond Empirical Risk Minimization | Zhang et al. | 2017 | [1710.09412v2](https://arxiv.org/abs/1710.09412v2) | 13
**MLP-Mixer**. MLP-Mixer: An all-MLP Architecture for Vision | Tolstikhin et al. | 2021 | [2105.01601v4](https://arxiv.org/abs/2105.01601v4) | 16
**MobileNet**. MobileNets: Efficient Convolutional Neural Networks for Mobile Vision Applications | Howard et al. | 2017 | [1704.04861v1](https://arxiv.org/abs/1704.04861v1) | 9
**MobileNetV2**. MobileNetV2: Inverted Residuals and Linear Bottlenecks | Sandler et al. | 2018 | [1801.04381v4](https://arxiv.org/abs/1801.04381v4) | 14
**MobileNetV3**. Searching for MobileNetV3 | Howard et al. | 2019 | [1905.02244v5](https://arxiv.org/abs/1905.02244v5) | 11
**MoCo**. Momentum Contrast for Unsupervised Visual Representation Learning | He et al. | 2019 | [1911.05722v3](https://arxiv.org/abs/1911.05722v3) | 12
**NaViT**. Patch n' Pack: NaViT, a Vision Transformer for any Aspect Ratio and Resolution | Dehghani et al. | 2023 | [2307.06304v1](https://arxiv.org/abs/2307.06304v1) | 26
**NeRF**. NeRF: Representing Scenes as Neural Radiance Fields for View Synthesis | Mildenhall et al. | 2020 | [2003.08934v2](https://arxiv.org/abs/2003.08934v2) | 25
**Non-local Networks**. Non-local Neural Networks | Wang et al. | 2017 | [1711.07971v3](https://arxiv.org/abs/1711.07971v3) | 10
**PointNet**. PointNet: Deep Learning on Point Sets for 3D Classification and Segmentation | Qi et al. | 2016 | [1612.00593v2](https://arxiv.org/abs/1612.00593v2) | 19
**RandAugment**. RandAugment: Practical automated data augmentation with a reduced search space | Cubuk et al. | 2019 | [1909.13719v2](https://arxiv.org/abs/1909.13719v2) | 13
**ResNet**. Deep Residual Learning for Image Recognition | He et al. | 2015 | [1512.03385v1](https://arxiv.org/abs/1512.03385v1) | 12
**ResNet v2**. Identity Mappings in Deep Residual Networks | He et al. | 2016 | [1603.05027v3](https://arxiv.org/abs/1603.05027v3) | 15
**ResNeXt**. Aggregated Residual Transformations for Deep Neural Networks | Xie et al. | 2016 | [1611.05431v2](https://arxiv.org/abs/1611.05431v2) | 10
**SAM 2**. SAM 2: Segment Anything in Images and Videos | Ravi et al. | 2024 | [2408.00714v2](https://arxiv.org/abs/2408.00714v2) | 42
**SE-Net**. Squeeze-and-Excitation Networks | Hu et al. | 2017 | [1709.01507v4](https://arxiv.org/abs/1709.01507v4) | 13
**SegFormer**. SegFormer: Simple and Efficient Design for Semantic Segmentation with Transformers | Xie et al. | 2021 | [2105.15203v3](https://arxiv.org/abs/2105.15203v3) | 18
**Segment Anything**. Segment Anything | Kirillov et al. | 2023 | [2304.02643v1](https://arxiv.org/abs/2304.02643v1) | 30
**SegNet**. SegNet: A Deep Convolutional Encoder-Decoder Architecture for Image Segmentation | Badrinarayanan et al. | 2015 | [1511.00561v3](https://arxiv.org/abs/1511.00561v3) | 14
**SimCLR**. A Simple Framework for Contrastive Learning of Visual Representations | Chen et al. | 2020 | [2002.05709v3](https://arxiv.org/abs/2002.05709v3) | 20
**SSD**. SSD: Single Shot MultiBox Detector | Liu et al. | 2015 | [1512.02325v5](https://arxiv.org/abs/1512.02325v5) | 17
**SSL Cookbook**. A Cookbook of Self-Supervised Learning | Balestriero et al. | 2023 | [2304.12210v2](https://arxiv.org/abs/2304.12210v2) | 71
**Swin Transformer**. Swin Transformer: Hierarchical Vision Transformer using Shifted Windows | Liu et al. | 2021 | [2103.14030v2](https://arxiv.org/abs/2103.14030v2) | 14
**Swin Transformer V2**. Swin Transformer V2: Scaling Up Capacity and Resolution | Liu et al. | 2021 | [2111.09883v2](https://arxiv.org/abs/2111.09883v2) | 15
**Transformer GAN**. Improved Transformer for High-Resolution GANs | Zhao et al. | 2021 | [2106.07631v3](https://arxiv.org/abs/2106.07631v3) | 19
**U-Net**. U-Net: Convolutional Networks for Biomedical Image Segmentation | Ronneberger et al. | 2015 | [1505.04597v1](https://arxiv.org/abs/1505.04597v1) | 8
**VAR**. Visual Autoregressive Modeling: Scalable Image Generation via Next-Scale Prediction | Tian et al. | 2024 | [2404.02905v2](https://arxiv.org/abs/2404.02905v2) | 19
**VGG**. Very Deep Convolutional Networks for Large-Scale Image Recognition | Simonyan & Zisserman | 2014 | [1409.1556v6](https://arxiv.org/abs/1409.1556v6) | 14
**VICReg**. VICReg: Variance-Invariance-Covariance Regularization for Self-Supervised Learning | Bardes et al. | 2021 | [2105.04906v3](https://arxiv.org/abs/2105.04906v3) | 23
**ViG Linear**. ViG: Linear-complexity Visual Sequence Learning with Gated Linear Attention | Liao et al. | 2024 | [2405.18425v2](https://arxiv.org/abs/2405.18425v2) | 18
**Vision Mamba**. Vision Mamba: Efficient Visual Representation Learning with Bidirectional State Space Model | Zhu et al. | 2024 | [2401.09417v3](https://arxiv.org/abs/2401.09417v3) | 14
**Vision-RWKV**. Vision-RWKV: Efficient and Scalable Visual Perception with RWKV-Like Architectures | Duan et al. | 2024 | [2403.02308v3](https://arxiv.org/abs/2403.02308v3) | 17
**ViT**. An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale | Dosovitskiy et al. | 2020 | [2010.11929v2](https://arxiv.org/abs/2010.11929v2) | 22
**ViT Analysis**. How Do Vision Transformers Work? | Park & Kim | 2022 | [2202.06709v4](https://arxiv.org/abs/2202.06709v4) | 26
**ViT Registers**. Vision Transformers Need Registers | Darcet et al. | 2023 | [2309.16588v2](https://arxiv.org/abs/2309.16588v2) | 21
**ViT Training**. How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers | Steiner et al. | 2021 | [2106.10270v2](https://arxiv.org/abs/2106.10270v2) | 16
**VMamba**. VMamba: Visual State Space Model | Liu et al. | 2024 | [2401.10166v4](https://arxiv.org/abs/2401.10166v4) | 33
**Wide ResNet**. Wide Residual Networks | Zagoruyko & Komodakis | 2016 | [1605.07146v4](https://arxiv.org/abs/1605.07146v4) | 15
**Xception**. Xception: Deep Learning with Depthwise Separable Convolutions | Chollet | 2016 | [1610.02357v3](https://arxiv.org/abs/1610.02357v3) | 8
**YOLO**. You Only Look Once: Unified, Real-Time Object Detection | Redmon et al. | 2015 | [1506.02640v5](https://arxiv.org/abs/1506.02640v5) | 10
**YOLO9000**. YOLO9000: Better, Faster, Stronger | Redmon & Farhadi | 2016 | [1612.08242v1](https://arxiv.org/abs/1612.08242v1) | 9
**YOLOv10**. YOLOv10: Real-Time End-to-End Object Detection | Wang et al. | 2024 | [2405.14458v2](https://arxiv.org/abs/2405.14458v2) | 21
**YOLOv3**. YOLOv3: An Incremental Improvement | Redmon & Farhadi | 2018 | [1804.02767v1](https://arxiv.org/abs/1804.02767v1) | 6
**YOLOv4**. YOLOv4: Optimal Speed and Accuracy of Object Detection | Bochkovskiy et al. | 2020 | [2004.10934v1](https://arxiv.org/abs/2004.10934v1) | 17
**YOLOv9**. YOLOv9: Learning What You Want to Learn Using Programmable Gradient Information | Wang et al. | 2024 | [2402.13616v2](https://arxiv.org/abs/2402.13616v2) | 18

## Адаптация

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**Alignment Survey**. Large Language Model Alignment: A Survey | Shen et al. | 2023 | [2309.15025v1](https://arxiv.org/abs/2309.15025v1) | 76
**AlphaEdit**. AlphaEdit: Null-Space Constrained Knowledge Editing for Language Models | Fang et al. | 2024 | [2410.02355v4](https://arxiv.org/abs/2410.02355v4) | 32
**Constitutional AI**. Constitutional AI: Harmlessness from AI Feedback | Bai et al. | 2022 | [2212.08073v1](https://arxiv.org/abs/2212.08073v1) | 34
**DAPO**. DAPO: An Open-Source LLM Reinforcement Learning System at Scale | Yu et al. | 2025 | [2503.14476v2](https://arxiv.org/abs/2503.14476v2) | 16
**DeepSeekMath**. DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models | Shao et al. | 2024 | [2402.03300v3](https://arxiv.org/abs/2402.03300v3) | 30
**DPO**. Direct Preference Optimization: Your Language Model is Secretly a Reward Model | Rafailov et al. | 2023 | [2305.18290v3](https://arxiv.org/abs/2305.18290v3) | 27
**Dr. GRPO**. Understanding R1-Zero-Like Training: A Critical Perspective | Liu et al. | 2025 | [2503.20783v2](https://arxiv.org/abs/2503.20783v2) | 20
**FLAN**. Scaling Instruction-Finetuned Language Models | Chung et al. | 2022 | [2210.11416v5](https://arxiv.org/abs/2210.11416v5) | 54
**FLAN v1**. Finetuned Language Models Are Zero-Shot Learners | Wei et al. | 2021 | [2109.01652v5](https://arxiv.org/abs/2109.01652v5) | 46
**GeLoRA**. GeLoRA: Geometric Adaptive Ranks For Efficient LoRA Fine-tuning | Ed-dib et al. | 2024 | [2412.09250v3](https://arxiv.org/abs/2412.09250v3) | 23
**Generative Reward Models**. Generative Reward Models | Mahan et al. | 2024 | [2410.12832v1](https://arxiv.org/abs/2410.12832v1) | 20
**GEPA**. GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning | Agrawal et al. | 2025 | [2507.19457v2](https://arxiv.org/abs/2507.19457v2) | 96
**GSPO**. Group Sequence Policy Optimization | Zheng et al. | 2025 | [2507.18071v2](https://arxiv.org/abs/2507.18071v2) | 7
**Hybrid LoRA Placement**. Where Should LoRA Go? Component-Type Placement in Hybrid Language Models | Borobia et al. | 2026 | [2604.22127v1](https://arxiv.org/abs/2604.22127v1) | 21
**IA³**. Few-Shot Parameter-Efficient Fine-Tuning is Better and Cheaper than In-Context Learning | Liu et al. | 2022 | [2205.05638v2](https://arxiv.org/abs/2205.05638v2) | 23
**InstructGPT**. Training language models to follow instructions with human feedback | Ouyang et al. | 2022 | [2203.02155v1](https://arxiv.org/abs/2203.02155v1) | 68
**Instruction Tuning GPT-4**. Instruction Tuning with GPT-4 | Peng et al. | 2023 | [2304.03277v1](https://arxiv.org/abs/2304.03277v1) | 12
**IPO**. A General Theoretical Paradigm to Understand Learning from Human Preferences | Azar et al. | 2023 | [2310.12036v2](https://arxiv.org/abs/2310.12036v2) | 13
**Knowledge Distillation**. Distilling the Knowledge in a Neural Network | Hinton et al. | 2015 | [1503.02531v1](https://arxiv.org/abs/1503.02531v1) | 9
**KTO**. KTO: Model Alignment as Prospect Theoretic Optimization | Ethayarajh et al. | 2024 | [2402.01306v5](https://arxiv.org/abs/2402.01306v5) | 21
**LLaMA-Adapter**. LLaMA-Adapter: Efficient Fine-tuning of Language Models with Zero-init Attention | Zhang et al. | 2023 | [2303.16199v3](https://arxiv.org/abs/2303.16199v3) | 30
**LoftQ**. LoftQ: LoRA-Fine-Tuning-Aware Quantization for Large Language Models | Li et al. | 2023 | [2310.08659v4](https://arxiv.org/abs/2310.08659v4) | 23
**LongLoRA**. LongLoRA: Efficient Fine-tuning of Long-Context Large Language Models | Chen et al. | 2023 | [2309.12307v3](https://arxiv.org/abs/2309.12307v3) | 19
**LoRA**. LoRA: Low-Rank Adaptation of Large Language Models | Hu et al. | 2021 | [2106.09685v2](https://arxiv.org/abs/2106.09685v2) | 26
**LoRA Retention**. LoRA Learns Less and Forgets Less | Biderman et al. | 2024 | [2405.09673v2](https://arxiv.org/abs/2405.09673v2) | 39
**LoRA Theory**. LoRA vs. Full Fine-Tuning: A Theoretical Perspective | Zindari et al. | 2026 | [2605.19018v1](https://arxiv.org/abs/2605.19018v1) | 42
**LoRA vs Full Tuning**. LoRA vs Full Fine-tuning: An Illusion of Equivalence | Shuttleworth et al. | 2024 | [2410.21228v3](https://arxiv.org/abs/2410.21228v3) | 29
**LoRA+**. LoRA+: Efficient Low Rank Adaptation of Large Models | Hayou et al. | 2024 | [2402.12354v2](https://arxiv.org/abs/2402.12354v2) | 24
**LoRA-Pro**. LoRA-Pro: Are Low-Rank Adapters Properly Optimized? | Wang et al. | 2024 | [2407.18242v3](https://arxiv.org/abs/2407.18242v3) | 22
**MIPRO**. Optimizing Instructions and Demonstrations for Multi-Stage Language Model Programs | Opsahl-Ong et al. | 2024 | [2406.11695v2](https://arxiv.org/abs/2406.11695v2) | 28
**MODPO**. Beyond One-Preference-Fits-All Alignment: Multi-Objective Direct Preference Optimization | Zhou et al. | 2023 | [2310.03708v4](https://arxiv.org/abs/2310.03708v4) | 28
**OLoRA**. OLoRA: Orthonormal Low-Rank Adaptation of Large Language Models | Büyükakyüz | 2024 | [2406.01775v2](https://arxiv.org/abs/2406.01775v2) | 10
**ORPO**. ORPO: Monolithic Preference Optimization without Reference Model | Hong et al. | 2024 | [2403.07691v2](https://arxiv.org/abs/2403.07691v2) | 22
**P-Tuning v2**. P-Tuning v2: Prompt Tuning Can Be Comparable to Fine-tuning Universally Across Scales and Tasks | Liu et al. | 2021 | [2110.07602v3](https://arxiv.org/abs/2110.07602v3) | 8
**PEFT Survey**. Parameter-Efficient Fine-Tuning Methods for Pretrained Language Models: A Critical Review and Assessment | Xu et al. | 2023 | [2312.12148v1](https://arxiv.org/abs/2312.12148v1) | 20
**PEFT-Bench**. PEFT-Bench: A Parameter-Efficient Fine-Tuning Methods Benchmark | Belanec et al. | 2025 | [2511.21285v3](https://arxiv.org/abs/2511.21285v3) | 20
**PiSSA**. PiSSA: Principal Singular Values and Singular Vectors Adaptation of Large Language Models | Meng et al. | 2024 | [2404.02948v4](https://arxiv.org/abs/2404.02948v4) | 34
**Prefix Tuning**. Prefix-Tuning: Optimizing Continuous Prompts for Generation | Li & Liang | 2021 | [2101.00190v1](https://arxiv.org/abs/2101.00190v1) | 15
**Prompt Tuning**. The Power of Scale for Parameter-Efficient Prompt Tuning | Lester et al. | 2021 | [2104.08691v2](https://arxiv.org/abs/2104.08691v2) | 15
**ProRL**. ProRL: Prolonged Reinforcement Learning Expands Reasoning Boundaries in Large Language Models | Liu et al. | 2025 | [2505.24864v1](https://arxiv.org/abs/2505.24864v1) | 26
**QLoRA**. QLoRA: Efficient Finetuning of Quantized LLMs | Dettmers et al. | 2023 | [2305.14314v1](https://arxiv.org/abs/2305.14314v1) | 26
**RM-R1**. RM-R1: Reward Modeling as Reasoning | Chen et al. | 2025 | [2505.02387v4](https://arxiv.org/abs/2505.02387v4) | 30
**Rubrics as Rewards**. Rubrics as Rewards: Reinforcement Learning Beyond Verifiable Domains | Gunjal et al. | 2025 | [2507.17746v2](https://arxiv.org/abs/2507.17746v2) | 20
**Self-Instruct**. Self-Instruct: Aligning Language Models with Self-Generated Instructions | Wang et al. | 2022 | [2212.10560v2](https://arxiv.org/abs/2212.10560v2) | 23
**SimPO**. SimPO: Simple Preference Optimization with a Reference-Free Reward | Meng et al. | 2024 | [2405.14734v3](https://arxiv.org/abs/2405.14734v3) | 32
**Sparrow Alignment**. Improving alignment of dialogue agents via targeted human judgements | Glaese et al. | 2022 | [2209.14375v1](https://arxiv.org/abs/2209.14375v1) | 77
**T0**. Multitask Prompted Training Enables Zero-Shot Task Generalization | Sanh et al. | 2021 | [2110.08207v3](https://arxiv.org/abs/2110.08207v3) | 216
**VeRA**. VeRA: Vector-based Random Matrix Adaptation | Kopiczko et al. | 2023 | [2310.11454v2](https://arxiv.org/abs/2310.11454v2) | 21
**WizardLM**. WizardLM: Empowering large pre-trained language models to follow complex instructions | Xu et al. | 2023 | [2304.12244v3](https://arxiv.org/abs/2304.12244v3) | 22
**WorldPM**. WorldPM: Scaling Human Preference Modeling | Wang et al. | 2025 | [2505.10527v2](https://arxiv.org/abs/2505.10527v2) | 34

## Мультимодальные модели

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**BLIP**. BLIP: Bootstrapping Language-Image Pre-training for Unified Vision-Language Understanding and Generation | Li et al. | 2022 | [2201.12086v2](https://arxiv.org/abs/2201.12086v2) | 12
**BLIP-2**. BLIP-2: Bootstrapping Language-Image Pre-training with Frozen Image Encoders and Large Language Models | Li et al. | 2023 | [2301.12597v3](https://arxiv.org/abs/2301.12597v3) | 13
**BLIP-3**. xGen-MM (BLIP-3): A Family of Open Large Multimodal Models | Xue et al. | 2024 | [2408.08872v4](https://arxiv.org/abs/2408.08872v4) | 12
**BLIP3-o**. BLIP3-o: A Family of Fully Open Unified Multimodal Models-Architecture, Training and Dataset | Chen et al. | 2025 | [2505.09568v1](https://arxiv.org/abs/2505.09568v1) | 17
**CLIP**. Learning Transferable Visual Models From Natural Language Supervision | Radford et al. | 2021 | [2103.00020v1](https://arxiv.org/abs/2103.00020v1) | 48
**Cosmos 3**. Cosmos 3: Omnimodal World Models for Physical AI | NVIDIA et al. | 2026 | [2606.02800v4](https://arxiv.org/abs/2606.02800v4) | 139
**DALL·E**. Zero-Shot Text-to-Image Generation | Ramesh et al. | 2021 | [2102.12092v2](https://arxiv.org/abs/2102.12092v2) | 20
**EVA-CLIP**. EVA-CLIP: Improved Training Techniques for CLIP at Scale | Sun et al. | 2023 | [2303.15389v1](https://arxiv.org/abs/2303.15389v1) | 7
**FiLM**. FiLM: Visual Reasoning with a General Conditioning Layer | Perez et al. | 2017 | [1709.07871v2](https://arxiv.org/abs/1709.07871v2) | 13
**Flamingo**. Flamingo: a Visual Language Model for Few-Shot Learning | Alayrac et al. | 2022 | [2204.14198v2](https://arxiv.org/abs/2204.14198v2) | 54
**HuBERT**. HuBERT: Self-Supervised Speech Representation Learning by Masked Prediction of Hidden Units | Hsu et al. | 2021 | [2106.07447v1](https://arxiv.org/abs/2106.07447v1) | 10
**HybridVLA**. HybridVLA: Collaborative Diffusion and Autoregression in a Unified Vision-Language-Action Model | Liu et al. | 2025 | [2503.10631v3](https://arxiv.org/abs/2503.10631v3) | 22
**ImageBind**. ImageBind: One Embedding Space To Bind Them All | Girdhar et al. | 2023 | [2305.05665v2](https://arxiv.org/abs/2305.05665v2) | 15
**Janus**. Janus: Decoupling Visual Encoding for Unified Multimodal Understanding and Generation | Wu et al. | 2024 | [2410.13848v1](https://arxiv.org/abs/2410.13848v1) | 24
**Janus-Pro**. Janus-Pro: Unified Multimodal Understanding and Generation with Data and Model Scaling | Chen et al. | 2025 | [2501.17811v1](https://arxiv.org/abs/2501.17811v1) | 13
**JanusFlow**. JanusFlow: Harmonizing Autoregression and Rectified Flow for Unified Multimodal Understanding and Generation | Ma et al. | 2024 | [2411.07975v2](https://arxiv.org/abs/2411.07975v2) | 25
**LLaVA**. Visual Instruction Tuning | Liu et al. | 2023 | [2304.08485v2](https://arxiv.org/abs/2304.08485v2) | 25
**LLaVA-1.5**. Improved Baselines with Visual Instruction Tuning | Liu et al. | 2023 | [2310.03744v2](https://arxiv.org/abs/2310.03744v2) | 15
**LLaVA-OneVision**. LLaVA-OneVision: Easy Visual Task Transfer | Li et al. | 2024 | [2408.03326v3](https://arxiv.org/abs/2408.03326v3) | 43
**LLaVA-Video**. LLaVA-Video: Video Instruction Tuning With Synthetic Data | Zhang et al. | 2024 | [2410.02713v3](https://arxiv.org/abs/2410.02713v3) | 24
**MiniCPM-V**. MiniCPM-V: A GPT-4V Level MLLM on Your Phone | Yao et al. | 2024 | [2408.01800v1](https://arxiv.org/abs/2408.01800v1) | 26
**MiniCPM-V 4.5**. MiniCPM-V 4.5: Cooking Efficient MLLMs via Architecture, Data, and Training Recipe | Yu et al. | 2025 | [2509.18154v1](https://arxiv.org/abs/2509.18154v1) | 25
**Multimodal Data Mixtures**. Scaling Laws for Multimodal Data Mixtures | Khandelwal et al. | 2026 | [2610.14423v4](https://arxiv.org/abs/2610.14423v4) | 27
**Native Multimodal Scaling**. Scaling Laws for Native Multimodal Models | Shukor et al. | 2025 | [2504.07951v4](https://arxiv.org/abs/2504.07951v4) | 22
**PaLM-E**. PaLM-E: An Embodied Multimodal Language Model | Driess et al. | 2023 | [2303.03378v1](https://arxiv.org/abs/2303.03378v1) | 18
**Qwen-VL**. Qwen-VL: A Versatile Vision-Language Model for Understanding, Localization, Text Reading, and Beyond | Bai et al. | 2023 | [2308.12966v3](https://arxiv.org/abs/2308.12966v3) | 24
**Qwen2-Audio**. Qwen2-Audio Technical Report | Chu et al. | 2024 | [2407.10759v1](https://arxiv.org/abs/2407.10759v1) | 16
**Qwen2-VL**. Qwen2-VL: Enhancing Vision-Language Model's Perception of the World at Any Resolution | Wang et al. | 2024 | [2409.12191v2](https://arxiv.org/abs/2409.12191v2) | 52
**Qwen2.5-VL**. Qwen2.5-VL Technical Report | Bai et al. | 2025 | [2502.13923v1](https://arxiv.org/abs/2502.13923v1) | 23
**Qwen3-Omni**. Qwen3-Omni Technical Report | Xu et al. | 2025 | [2509.17765v1](https://arxiv.org/abs/2509.17765v1) | 25
**Qwen3-VL**. Qwen3-VL Technical Report | Bai et al. | 2025 | [2511.21631v2](https://arxiv.org/abs/2511.21631v2) | 42
**Qwen3-VL-Embedding**. Qwen3-VL-Embedding and Qwen3-VL-Reranker: A Unified Framework for State-of-the-Art Multimodal Retrieval and Ranking | Li et al. | 2026 | [2601.04720v2](https://arxiv.org/abs/2601.04720v2) | 23
**Qwen3.5-Omni**. Qwen3.5-Omni Technical Report | Team | 2026 | [2604.15804v2](https://arxiv.org/abs/2604.15804v2) | 28
**Show-o**. Show-o: One Single Transformer to Unify Multimodal Understanding and Generation | Xie et al. | 2024 | [2408.12528v7](https://arxiv.org/abs/2408.12528v7) | 25
**Show-o2**. Show-o2: Improved Native Unified Multimodal Models | Xie et al. | 2025 | [2506.15564v3](https://arxiv.org/abs/2506.15564v3) | 22
**SigLIP**. Sigmoid Loss for Language Image Pre-Training | Zhai et al. | 2023 | [2303.15343v4](https://arxiv.org/abs/2303.15343v4) | 17
**SigLIP 2**. SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features | Tschannen et al. | 2025 | [2502.14786v1](https://arxiv.org/abs/2502.14786v1) | 20
**Unified Multimodal Pretraining**. Emerging Properties in Unified Multimodal Pretraining | Deng et al. | 2025 | [2505.14683v3](https://arxiv.org/abs/2505.14683v3) | 37
**V-JEPA 2**. V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning | Assran et al. | 2025 | [2506.09985v1](https://arxiv.org/abs/2506.09985v1) | 48
**VisionZip**. VisionZip: Longer is Better but Not Necessary in Vision Language Models | Yang et al. | 2024 | [2412.04467v2](https://arxiv.org/abs/2412.04467v2) | 28
**ViT-22B**. Scaling Vision Transformers to 22 Billion Parameters | Dehghani et al. | 2023 | [2302.05442v1](https://arxiv.org/abs/2302.05442v1) | 41
**wav2vec 2.0**. wav2vec 2.0: A Framework for Self-Supervised Learning of Speech Representations | Baevski et al. | 2020 | [2006.11477v3](https://arxiv.org/abs/2006.11477v3) | 19
**Whisper**. Robust Speech Recognition via Large-Scale Weak Supervision | Radford et al. | 2022 | [2212.04356v1](https://arxiv.org/abs/2212.04356v1) | 28

## Flow Matching и генеративные потоки

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**Bayesian Flow Networks**. Bayesian Flow Networks | Graves et al. | 2023 | [2308.07037v6](https://arxiv.org/abs/2308.07037v6) | 51
**Bespoke Non-Stationary Solvers**. Bespoke Non-Stationary Solvers for Fast Sampling of Diffusion and Flow Models | Shaul et al. | 2024 | [2403.01329v1](https://arxiv.org/abs/2403.01329v1) | 23
**Bespoke Solvers**. Bespoke Solvers for Generative Flow Models | Shaul et al. | 2023 | [2310.19075v1](https://arxiv.org/abs/2310.19075v1) | 31
**Categorical Flow Matching**. Categorical Flow Matching on Statistical Manifolds | Cheng et al. | 2024 | [2405.16441v4](https://arxiv.org/abs/2405.16441v4) | 26
**Conditional Flow Matching**. Improving and generalizing flow-based generative models with minibatch optimal transport | Tong et al. | 2023 | [2302.00482v4](https://arxiv.org/abs/2302.00482v4) | 34
**Conditional Interpolants**. Stochastic interpolants with data-dependent couplings | Albergo et al. | 2023 | [2310.03725v3](https://arxiv.org/abs/2310.03725v3) | 18
**Contrastive Flow Matching**. Contrastive Flow Matching | Stoica et al. | 2025 | [2506.05350v1](https://arxiv.org/abs/2506.05350v1) | 13
**D-Flow**. D-Flow: Differentiating through Flows for Controlled Generation | Ben-Hamu et al. | 2024 | [2402.14017v2](https://arxiv.org/abs/2402.14017v2) | 22
**Discrete Flow Matching**. Discrete Flow Matching | Gat et al. | 2024 | [2407.15595v2](https://arxiv.org/abs/2407.15595v2) | 38
**DSBM**. Diffusion Schrödinger Bridge Matching | Shi et al. | 2023 | [2303.16852v3](https://arxiv.org/abs/2303.16852v3) | 41
**Equivariant Flow Matching**. Equivariant flow matching | Klein et al. | 2023 | [2306.15030v2](https://arxiv.org/abs/2306.15030v2) | 25
**Explicit Flow Matching**. Explicit Flow Matching: On The Theory of Flow Matching Algorithms with Applications | Ryzhakov et al. | 2024 | [2402.03232v2](https://arxiv.org/abs/2402.03232v2) | 34
**FFJORD**. FFJORD: Free-form Continuous Dynamics for Scalable Reversible Generative Models | Grathwohl et al. | 2018 | [1810.01367v3](https://arxiv.org/abs/1810.01367v3) | 13
**FireFlow**. FireFlow: Fast Inversion of Rectified Flow for Image Semantic Editing | Deng et al. | 2024 | [2412.07517v1](https://arxiv.org/abs/2412.07517v1) | 17
**Flow Geometry**. Geometry and Stochastic Analysis of Flow and Diffusion Models: A Survey | Mirafzali & Marinescu | 2026 | [2611.12107v1](https://arxiv.org/abs/2611.12107v1) | 134
**Flow Map Matching**. Flow map matching with stochastic interpolants: A mathematical framework for consistency models | Boffi et al. | 2024 | [2406.07507v2](https://arxiv.org/abs/2406.07507v2) | 32
**Flow Matching and Diffusion**. An Introduction to Flow Matching and Diffusion Models | Holderrieth & Erives | 2025 | [2506.02070v3](https://arxiv.org/abs/2506.02070v3) | 84
**Flow Matching Boost**. Boosting Latent Diffusion with Flow Matching | Schusterbauer et al. | 2023 | [2312.07360v3](https://arxiv.org/abs/2312.07360v3) | 22
**Flow Matching Error Bounds**. Error Bounds for Flow Matching Methods | Benton et al. | 2023 | [2305.16860v2](https://arxiv.org/abs/2305.16860v2) | 17
**Flow Matching Guide**. Flow Matching Guide and Code | Lipman et al. | 2024 | [2412.06264v1](https://arxiv.org/abs/2412.06264v1) | 83
**Flow Matching Minimax**. Flow matching achieves almost minimax optimal convergence | Fukumizu et al. | 2024 | [2405.20879v2](https://arxiv.org/abs/2405.20879v2) | 45
**Functional Flow Matching**. Functional Flow Matching | Kerrigan et al. | 2023 | [2305.17209v2](https://arxiv.org/abs/2305.17209v2) | 28
**Generative Models Measure Theory**. A Unified Measure-Theoretic View of Diffusion, Score-Based, and Flow Matching Generative Models | Ranganath & Singhal | 2026 | [2605.06829v1](https://arxiv.org/abs/2605.06829v1) | 62
**Guided Flows**. Guided Flows for Generative Modeling and Decision Making | Zheng et al. | 2023 | [2311.13443v2](https://arxiv.org/abs/2311.13443v2) | 17
**Interpolant Flows**. Building Normalizing Flows with Stochastic Interpolants | Albergo & Vanden-Eijnden | 2022 | [2209.15571v3](https://arxiv.org/abs/2209.15571v3) | 29
**Latent Flow Matching**. Flow Matching in Latent Space | Dao et al. | 2023 | [2307.08698v1](https://arxiv.org/abs/2307.08698v1) | 34
**Marginal Rectified Flow**. Rectified Flow: A Marginal Preserving Approach to Optimal Transport | Liu | 2022 | [2209.14577v1](https://arxiv.org/abs/2209.14577v1) | 24
**Multisample Flow Matching**. Multisample Flow Matching: Straightening Flows with Minibatch Couplings | Pooladian et al. | 2023 | [2304.14772v2](https://arxiv.org/abs/2304.14772v2) | 29
**Optimal Flow Matching**. Optimal Flow Matching: Learning Straight Trajectories in Just One Step | Kornilov et al. | 2024 | [2403.13117v3](https://arxiv.org/abs/2403.13117v3) | 26
**OT-Flow**. OT-Flow: Fast and Accurate Continuous Normalizing Flows via Optimal Transport | Onken et al. | 2020 | [2006.00104v5](https://arxiv.org/abs/2006.00104v5) | 19
**PeRFlow**. PeRFlow: Piecewise Rectified Flow as Universal Plug-and-Play Accelerator | Yan et al. | 2024 | [2405.07510v5](https://arxiv.org/abs/2405.07510v5) | 16
**Rectified Flow Inversion**. Taming Rectified Flow for Inversion and Editing | Wang et al. | 2024 | [2411.04746v3](https://arxiv.org/abs/2411.04746v3) | 15
**Rectified Flow Training**. Improving the Training of Rectified Flows | Lee et al. | 2024 | [2405.20320v2](https://arxiv.org/abs/2405.20320v2) | 28
**Riemannian Continuous Flows**. Riemannian Continuous Normalizing Flows | Mathieu & Nickel | 2020 | [2006.10605v2](https://arxiv.org/abs/2006.10605v2) | 23
**Riemannian Flow Matching**. Flow Matching on General Geometries | Chen & Lipman | 2023 | [2302.03660v3](https://arxiv.org/abs/2302.03660v3) | 24
**Simulation-Free Schrödinger Bridges**. Simulation-free Schrödinger bridges via score and flow matching | Tong et al. | 2023 | [2307.03672v3](https://arxiv.org/abs/2307.03672v3) | 29
**Stable Flow**. Stable Flow: Vital Layers for Training-Free Image Editing | Avrahami et al. | 2024 | [2411.14430v2](https://arxiv.org/abs/2411.14430v2) | 37
**Stochastic Interpolants**. Stochastic Interpolants: A Unifying Framework for Flows and Diffusions | Albergo et al. | 2023 | [2303.08797v4](https://arxiv.org/abs/2303.08797v4) | 80
**Stochastic Normalizing Flows**. Stochastic Normalizing Flows | Hodgkinson et al. | 2020 | [2002.09547v2](https://arxiv.org/abs/2002.09547v2) | 17
**StyleFlow**. StyleFlow: Attribute-conditioned Exploration of StyleGAN-Generated Images using Conditional Continuous Normalizing Flows | Abdal et al. | 2020 | [2008.02401v2](https://arxiv.org/abs/2008.02401v2) | 22
**Trajectory Curvature**. Minimizing Trajectory Curvature of ODE-based Generative Models | Lee et al. | 2023 | [2301.12003v3](https://arxiv.org/abs/2301.12003v3) | 17

## Смеси экспертов

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**AdaMix**. AdaMix: Mixture-of-Adaptations for Parameter-efficient Model Tuning | Wang et al. | 2022 | [2205.12410v2](https://arxiv.org/abs/2205.12410v2) | 17
**BASE Layers**. BASE Layers: Simplifying Training of Large, Sparse Models | Lewis et al. | 2021 | [2103.16716v1](https://arxiv.org/abs/2103.16716v1) | 11
**Branch-Train-Merge**. Branch-Train-Merge: Embarrassingly Parallel Training of Expert Language Models | Li et al. | 2022 | [2208.03306v1](https://arxiv.org/abs/2208.03306v1) | 29
**Branch-Train-MiX**. Branch-Train-MiX: Mixing Expert LLMs into a Mixture-of-Experts LLM | Sukhbaatar et al. | 2024 | [2403.07816v1](https://arxiv.org/abs/2403.07816v1) | 21
**DeepSeekMoE**. DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models | Dai et al. | 2024 | [2401.06066v1](https://arxiv.org/abs/2401.06066v1) | 33
**DeepSpeed-MoE**. DeepSpeed-MoE: Advancing Mixture-of-Experts Inference and Training to Power Next-Generation AI Scale | Rajbhandari et al. | 2022 | [2201.05596v2](https://arxiv.org/abs/2201.05596v2) | 31
**DEMix**. DEMix Layers: Disentangling Domains for Modular Language Modeling | Gururangan et al. | 2021 | [2108.05036v2](https://arxiv.org/abs/2108.05036v2) | 21
**Expert Choice**. Mixture-of-Experts with Expert Choice Routing | Zhou et al. | 2022 | [2202.09368v2](https://arxiv.org/abs/2202.09368v2) | 14
**Hash Layers**. Hash Layers For Large Sparse Models | Roller et al. | 2021 | [2106.04426v3](https://arxiv.org/abs/2106.04426v3) | 16
**HDA-MoE**. HDA-MoE: Hybrid Parallelism and Dynamic, Adaptive Scheduling for Mixture-of-Experts with 3D Near-Memory Processing | Huang et al. | 2026 | [2609.08682v1](https://arxiv.org/abs/2609.08682v1) | 14
**JetMoE**. JetMoE: Reaching Llama2 Performance with 0.1M Dollars | Shen et al. | 2024 | [2404.07413v1](https://arxiv.org/abs/2404.07413v1) | 16
**LIMoE**. Multimodal Contrastive Learning with LIMoE: the Language-Image Mixture of Experts | Mustafa et al. | 2022 | [2206.02770v1](https://arxiv.org/abs/2206.02770v1) | 47
**LLaMA-MoE**. LLaMA-MoE: Building Mixture-of-Experts from LLaMA with Continual Pre-training | Zhu et al. | 2024 | [2406.16554v1](https://arxiv.org/abs/2406.16554v1) | 15
**LoRAMoE**. LoRAMoE: Alleviate World Knowledge Forgetting in Large Language Models via MoE-Style Plugin | Dou et al. | 2023 | [2312.09979v4](https://arxiv.org/abs/2312.09979v4) | 14
**MixLoRA**. MixLoRA: Enhancing Large Language Models Fine-Tuning with LoRA-based Mixture of Experts | Li et al. | 2024 | [2404.15159v3](https://arxiv.org/abs/2404.15159v3) | 18
**Mixture of Attention Heads**. Mixture of Attention Heads: Selecting Attention Heads Per Token | Zhang et al. | 2022 | [2210.05144v1](https://arxiv.org/abs/2210.05144v1) | 13
**Mixture of Recursions**. Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation | Bae et al. | 2025 | [2507.10524v3](https://arxiv.org/abs/2507.10524v3) | 38
**Mod-Squad**. Mod-Squad: Designing Mixture of Experts As Modular Multi-Task Learners | Chen et al. | 2022 | [2212.08066v1](https://arxiv.org/abs/2212.08066v1) | 15
**ModuleFormer**. ModuleFormer: Modularity Emerges from Mixture-of-Experts | Shen et al. | 2023 | [2306.04640v2](https://arxiv.org/abs/2306.04640v2) | 17
**MoE Load Balancing**. Demons in the Detail: On Implementing Load Balancing Loss for Training Specialized Mixture-of-Expert Models | Qiu et al. | 2025 | [2501.11873v2](https://arxiv.org/abs/2501.11873v2) | 11
**MoE Survey**. A Survey on Mixture of Experts in Large Language Models | Cai et al. | 2024 | [2407.06204v3](https://arxiv.org/abs/2407.06204v3) | 29
**MoE-Lightning**. MoE-Lightning: High-Throughput MoE Inference on Memory-constrained GPUs | Cao et al. | 2024 | [2411.11217v1](https://arxiv.org/abs/2411.11217v1) | 15
**MoE-LLaVA**. MoE-LLaVA: Mixture of Experts for Large Vision-Language Models | Lin et al. | 2024 | [2401.15947v5](https://arxiv.org/abs/2401.15947v5) | 22
**MoEfication**. MoEfication: Transformer Feed-forward Layers are Mixtures of Experts | Zhang et al. | 2021 | [2110.01786v3](https://arxiv.org/abs/2110.01786v3) | 14
**MoELoRA**. MoELoRA: Contrastive Learning Guided Mixture of Experts on Parameter-Efficient Fine-Tuning for Large Language Models | Luo et al. | 2024 | [2402.12851v1](https://arxiv.org/abs/2402.12851v1) | 12
**MoEUT**. MoEUT: Mixture-of-Experts Universal Transformers | Csordás et al. | 2024 | [2405.16039v2](https://arxiv.org/abs/2405.16039v2) | 19
**OLMoE**. OLMoE: Open Mixture-of-Experts Language Models | Muennighoff et al. | 2024 | [2409.02060v2](https://arxiv.org/abs/2409.02060v2) | 63
**OpenMoE**. OpenMoE: An Early Effort on Open Mixture-of-Experts Language Models | Xue et al. | 2024 | [2402.01739v2](https://arxiv.org/abs/2402.01739v2) | 26
**SiRA**. SiRA: Sparse Mixture of Low Rank Adaptation | Zhu et al. | 2023 | [2311.09179v1](https://arxiv.org/abs/2311.09179v1) | 7
**Skywork-MoE**. Skywork-MoE: A Deep Dive into Training Techniques for Mixture-of-Experts Language Models | Wei et al. | 2024 | [2406.06563v1](https://arxiv.org/abs/2406.06563v1) | 14
**Soft Merging of Experts**. Soft Merging of Experts with Adaptive Routing | Muqeeth et al. | 2023 | [2306.03745v2](https://arxiv.org/abs/2306.03745v2) | 42
**Soft MoE**. From Sparse to Soft Mixtures of Experts | Puigcerver et al. | 2023 | [2308.00951v2](https://arxiv.org/abs/2308.00951v2) | 33
**Sparse Experts Survey**. A Review of Sparse Expert Models in Deep Learning | Fedus et al. | 2022 | [2209.01667v1](https://arxiv.org/abs/2209.01667v1) | 23
**Sparse Universal Transformer**. Sparse Universal Transformer | Tan et al. | 2023 | [2310.07096v1](https://arxiv.org/abs/2310.07096v1) | 13
**Sparse Upcycling**. Sparse Upcycling: Training Mixture-of-Experts from Dense Checkpoints | Komatsuzaki et al. | 2022 | [2212.05055v2](https://arxiv.org/abs/2212.05055v2) | 27
**ST-MoE**. ST-MoE: Designing Stable and Transferable Sparse Expert Models | Zoph et al. | 2022 | [2202.08906v2](https://arxiv.org/abs/2202.08906v2) | 38
**Tutel**. Tutel: Adaptive Mixture-of-Experts at Scale | Hwang et al. | 2022 | [2206.03382v2](https://arxiv.org/abs/2206.03382v2) | 19
**Vision MoE Routing**. Routers in Vision Mixture of Experts: An Empirical Study | Liu et al. | 2024 | [2401.15969v2](https://arxiv.org/abs/2401.15969v2) | 18

## Эффективное обучение

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**AdaLoRA**. AdaLoRA: Adaptive Budget Allocation for Parameter-Efficient Fine-Tuning | Zhang et al. | 2023 | [2303.10512v2](https://arxiv.org/abs/2303.10512v2) | 17
**Adapters**. Parameter-Efficient Transfer Learning for NLP | Houlsby et al. | 2019 | [1902.00751v2](https://arxiv.org/abs/1902.00751v2) | 13
**ChunkFT**. ChunkFT: Byte-Streamed Optimization for Memory-Efficient Full Fine-Tuning | Liu et al. | 2026 | [2605.21177v1](https://arxiv.org/abs/2605.21177v1) | 34
**COAT**. COAT: Compressing Optimizer states and Activation for Memory-Efficient FP8 Training | Xi et al. | 2024 | [2410.19313v3](https://arxiv.org/abs/2410.19313v3) | 22
**Compute Trends**. Compute Trends Across Three Eras of Machine Learning | Sevilla et al. | 2022 | [2202.05924v2](https://arxiv.org/abs/2202.05924v2) | 25
**Curriculum LR Decay**. How Learning Rate Decay Wastes Your Best Data in Curriculum-Based LLM Pretraining | Luo et al. | 2025 | [2511.18903v3](https://arxiv.org/abs/2511.18903v3) | 32
**DoRA**. DoRA: Weight-Decomposed Low-Rank Adaptation | Liu et al. | 2024 | [2402.09353v6](https://arxiv.org/abs/2402.09353v6) | 23
**DropBlock**. DropBlock: A regularization method for convolutional networks | Ghiasi et al. | 2018 | [1810.12890v1](https://arxiv.org/abs/1810.12890v1) | 11
**EMLoC**. EMLoC: Emulator-based Memory-efficient Fine-tuning with LoRA Correction | Lin et al. | 2025 | [2506.12015v2](https://arxiv.org/abs/2506.12015v2) | 20
**FlashAttention**. FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness | Dao et al. | 2022 | [2205.14135v2](https://arxiv.org/abs/2205.14135v2) | 34
**FlashAttention-2**. FlashAttention-2: Faster Attention with Better Parallelism and Work Partitioning | Dao | 2023 | [2307.08691v1](https://arxiv.org/abs/2307.08691v1) | 14
**FlashAttention-3**. FlashAttention-3: Fast and Accurate Attention with Asynchrony and Low-precision | Shah et al. | 2024 | [2407.08608v2](https://arxiv.org/abs/2407.08608v2) | 22
**FP8-LM**. FP8-LM: Training FP8 Large Language Models | Peng et al. | 2023 | [2310.18313v2](https://arxiv.org/abs/2310.18313v2) | 23
**GELU**. Gaussian Error Linear Units (GELUs) | Hendrycks & Gimpel | 2016 | [1606.08415v5](https://arxiv.org/abs/1606.08415v5) | 10
**GQA**. GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints | Ainslie et al. | 2023 | [2305.13245v3](https://arxiv.org/abs/2305.13245v3) | 7
**LCSB**. LCSB: Layer-Cyclic Selective Backpropagation for Memory-Efficient On-Device LLM Fine-Tuning | Park et al. | 2026 | [2602.13073v1](https://arxiv.org/abs/2602.13073v1) | 12
**LISA**. LISA: Layerwise Importance Sampling for Memory-Efficient Large Language Model Fine-Tuning | Pan et al. | 2024 | [2403.17919v4](https://arxiv.org/abs/2403.17919v4) | 24
**Lottery Ticket**. The Lottery Ticket Hypothesis: Finding Sparse, Trainable Neural Networks | Frankle & Carbin | 2018 | [1803.03635v5](https://arxiv.org/abs/1803.03635v5) | 42
**MEFT**. MEFT: Memory-Efficient Fine-Tuning through Sparse Adapter | Hao et al. | 2024 | [2406.04984v1](https://arxiv.org/abs/2406.04984v1) | 14
**Megatron-LM**. Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism | Shoeybi et al. | 2019 | [1909.08053v4](https://arxiv.org/abs/1909.08053v4) | 15
**Mesh-TensorFlow**. Mesh-TensorFlow: Deep Learning for Supercomputers | Shazeer et al. | 2018 | [1811.02084v1](https://arxiv.org/abs/1811.02084v1) | 16
**Mixed Precision**. Mixed Precision Training | Micikevicius et al. | 2017 | [1710.03740v3](https://arxiv.org/abs/1710.03740v3) | 12
**OptiSelect**. OptiSelect: How does the Optimizer Shape Data Curriculum? | Fan et al. | 2026 | [2610.03432v1](https://arxiv.org/abs/2610.03432v1) | 44
**PiKE**. PiKE: Adaptive Data Mixing for Large-Scale Multi-Task Learning Under Low Gradient Conflicts | Li et al. | 2025 | [2502.06244v2](https://arxiv.org/abs/2502.06244v2) | 33
**Pre-LN**. On Layer Normalization in the Transformer Architecture | Xiong et al. | 2020 | [2002.04745v2](https://arxiv.org/abs/2002.04745v2) | 17
**PReLU**. Delving Deep into Rectifiers: Surpassing Human-Level Performance on ImageNet Classification | He et al. | 2015 | [1502.01852v1](https://arxiv.org/abs/1502.01852v1) | 11
**ProSparse**. ProSparse: Introducing and Enhancing Intrinsic Activation Sparsity within Large Language Models | Song et al. | 2024 | [2402.13516v7](https://arxiv.org/abs/2402.13516v7) | 19
**Random Seeds**. Torch.manual_seed(3407) is all you need: On the influence of random seeds in deep learning architectures for computer vision | Picard | 2021 | [2109.08203v2](https://arxiv.org/abs/2109.08203v2) | 9
**RNN Regularization**. Recurrent Neural Network Regularization | Zaremba et al. | 2014 | [1409.2329v5](https://arxiv.org/abs/1409.2329v5) | 8
**RoFormer**. RoFormer: Enhanced Transformer with Rotary Position Embedding | Su et al. | 2021 | [2104.09864v5](https://arxiv.org/abs/2104.09864v5) | 14
**Sequence Packing**. Efficient Sequence Packing without Cross-contamination: Accelerating Large Language Models without Impacting Performance | Krell et al. | 2021 | [2107.02027v2](https://arxiv.org/abs/2107.02027v2) | 51
**SlimFit**. SlimFit: Memory-Efficient Fine-Tuning of Transformer-based Models Using Training Dynamics | Ardakani et al. | 2023 | [2305.18513v1](https://arxiv.org/abs/2305.18513v1) | 19
**Sub-4-bit Tuning**. Memory-Efficient Fine-Tuning of Compressed Large Language Models via sub-4-bit Integer Quantization | Kim et al. | 2023 | [2305.14152v2](https://arxiv.org/abs/2305.14152v2) | 21
**Swish Activation**. Searching for Activation Functions | Ramachandran et al. | 2017 | [1710.05941v2](https://arxiv.org/abs/1710.05941v2) | 13
**TensorFlow**. TensorFlow: Large-Scale Machine Learning on Heterogeneous Distributed Systems | Abadi et al. | 2016 | [1603.04467v2](https://arxiv.org/abs/1603.04467v2) | 19
**UDA**. Unsupervised Data Augmentation for Consistency Training | Xie et al. | 2019 | [1904.12848v6](https://arxiv.org/abs/1904.12848v6) | 20
**ZeRO**. ZeRO: Memory Optimizations Toward Training Trillion Parameter Models | Rajbhandari et al. | 2019 | [1910.02054v3](https://arxiv.org/abs/1910.02054v3) | 24

## Оценка и рассуждения

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**AI2 ARC**. Think you have Solved Question Answering? Try ARC, the AI2 Reasoning Challenge | Clark et al. | 2018 | [1803.05457v1](https://arxiv.org/abs/1803.05457v1) | 10
**BIG-bench**. Beyond the Imitation Game: Quantifying and extrapolating the capabilities of language models | Srivastava et al. | 2022 | [2206.04615v3](https://arxiv.org/abs/2206.04615v3) | 95
**Chain of Thought**. Chain-of-Thought Prompting Elicits Reasoning in Large Language Models | Wei et al. | 2022 | [2201.11903v6](https://arxiv.org/abs/2201.11903v6) | 43
**Chatbot Arena**. Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference | Chiang et al. | 2024 | [2403.04132v1](https://arxiv.org/abs/2403.04132v1) | 29
**Circuit Efficiency**. Explaining grokking through circuit efficiency | Varma et al. | 2023 | [2309.02390v1](https://arxiv.org/abs/2309.02390v1) | 28
**Emergent Abilities**. Emergent Abilities of Large Language Models | Wei et al. | 2022 | [2206.07682v2](https://arxiv.org/abs/2206.07682v2) | 30
**Grokking**. Grokking: Generalization Beyond Overfitting on Small Algorithmic Datasets | Power et al. | 2022 | [2201.02177v1](https://arxiv.org/abs/2201.02177v1) | 10
**GSM8K**. Training Verifiers to Solve Math Word Problems | Cobbe et al. | 2021 | [2110.14168v2](https://arxiv.org/abs/2110.14168v2) | 22
**HELM**. Holistic Evaluation of Language Models | Liang et al. | 2022 | [2211.09110v2](https://arxiv.org/abs/2211.09110v2) | 162
**In-Context Learning Survey**. A Survey on In-context Learning | Dong et al. | 2022 | [2301.00234v6](https://arxiv.org/abs/2301.00234v6) | 22
**LIMO**. LIMO: Less is More for Reasoning | Ye et al. | 2025 | [2502.03387v3](https://arxiv.org/abs/2502.03387v3) | 16
**MATH**. Measuring Mathematical Problem Solving With the MATH Dataset | Hendrycks et al. | 2021 | [2103.03874v2](https://arxiv.org/abs/2103.03874v2) | 22
**METR Time Horizons**. Measuring AI Ability to Complete Long Software Tasks | Kwa et al. | 2025 | [2503.14499v4](https://arxiv.org/abs/2503.14499v4) | 45
**MLPerf Inference**. MLPerf Inference Benchmark | Reddi et al. | 2019 | [1911.02549v2](https://arxiv.org/abs/1911.02549v2) | 15
**MMBench**. MMBench: Is Your Multi-modal Model an All-around Player? | Liu et al. | 2023 | [2307.06281v5](https://arxiv.org/abs/2307.06281v5) | 30
**MMLU**. Measuring Massive Multitask Language Understanding | Hendrycks et al. | 2020 | [2009.03300v3](https://arxiv.org/abs/2009.03300v3) | 27
**Model Memorization**. How much do language models memorize? | Morris et al. | 2025 | [2505.24832v3](https://arxiv.org/abs/2505.24832v3) | 21
**MT-Bench**. Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena | Zheng et al. | 2023 | [2306.05685v4](https://arxiv.org/abs/2306.05685v4) | 29
**PAL**. PAL: Program-aided Language Models | Gao et al. | 2022 | [2211.10435v2](https://arxiv.org/abs/2211.10435v2) | 34
**Process Supervision**. Let's Verify Step by Step | Lightman et al. | 2023 | [2305.20050v1](https://arxiv.org/abs/2305.20050v1) | 29
**Quiet-STaR**. Quiet-STaR: Language Models Can Teach Themselves to Think Before Speaking | Zelikman et al. | 2024 | [2403.09629v2](https://arxiv.org/abs/2403.09629v2) | 26
**ReAct**. ReAct: Synergizing Reasoning and Acting in Language Models | Yao et al. | 2022 | [2210.03629v3](https://arxiv.org/abs/2210.03629v3) | 33
**Reasoning Survey**. Reasoning Beyond Limits: Advances and Open Problems for LLMs | Ferrag et al. | 2025 | [2503.22732v2](https://arxiv.org/abs/2503.22732v2) | 52
**Self-Consistency**. Self-Consistency Improves Chain of Thought Reasoning in Language Models | Wang et al. | 2022 | [2203.11171v4](https://arxiv.org/abs/2203.11171v4) | 24
**Self-Debugging**. Teaching Large Language Models to Self-Debug | Chen et al. | 2023 | [2304.05128v2](https://arxiv.org/abs/2304.05128v2) | 78
**SQuAD 2.0**. Know What You Don't Know: Unanswerable Questions for SQuAD | Rajpurkar et al. | 2018 | [1806.03822v1](https://arxiv.org/abs/1806.03822v1) | 9
**SWE-bench**. SWE-bench: Can Language Models Resolve Real-World GitHub Issues? | Jimenez et al. | 2023 | [2310.06770v3](https://arxiv.org/abs/2310.06770v3) | 52
**Test-Time Compute**. Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters | Snell et al. | 2024 | [2408.03314v1](https://arxiv.org/abs/2408.03314v1) | 37
**Toolformer**. Toolformer: Language Models Can Teach Themselves to Use Tools | Schick et al. | 2023 | [2302.04761v1](https://arxiv.org/abs/2302.04761v1) | 17
**Tree of Thoughts**. Tree of Thoughts: Deliberate Problem Solving with Large Language Models | Yao et al. | 2023 | [2305.10601v2](https://arxiv.org/abs/2305.10601v2) | 14
**TruthfulQA**. TruthfulQA: Measuring How Models Mimic Human Falsehoods | Lin et al. | 2021 | [2109.07958v2](https://arxiv.org/abs/2109.07958v2) | 39
**Zero-Shot CoT**. Large Language Models are Zero-Shot Reasoners | Kojima et al. | 2022 | [2205.11916v4](https://arxiv.org/abs/2205.11916v4) | 42

## Квантизация и инференс

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**AWQ**. AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration | Lin et al. | 2023 | [2306.00978v6](https://arxiv.org/abs/2306.00978v6) | 15
**BitNet**. BitNet: Scaling 1-bit Transformers for Large Language Models | Wang et al. | 2023 | [2310.11453v1](https://arxiv.org/abs/2310.11453v1) | 14
**BitNet b1.58**. The Era of 1-bit LLMs: All Large Language Models are in 1.58 Bits | Ma et al. | 2024 | [2402.17764v1](https://arxiv.org/abs/2402.17764v1) | 8
**EAGLE**. EAGLE: Speculative Sampling Requires Rethinking Feature Uncertainty | Li et al. | 2024 | [2401.15077v3](https://arxiv.org/abs/2401.15077v3) | 13
**GPTQ**. GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers | Frantar et al. | 2022 | [2210.17323v2](https://arxiv.org/abs/2210.17323v2) | 16
**H2O Cache**. H\$_2\$O: Heavy-Hitter Oracle for Efficient Generative Inference of Large Language Models | Zhang et al. | 2023 | [2306.14048v3](https://arxiv.org/abs/2306.14048v3) | 49
**Hybrid State Quantization**. Joint KV-Cache and Recurrent-State Quantization in Hybrid Linear-Attention LLMs | Shin | 2026 | [2611.38968v1](https://arxiv.org/abs/2611.38968v1) | 18
**KIVI**. KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache | Liu et al. | 2024 | [2402.02750v2](https://arxiv.org/abs/2402.02750v2) | 15
**LLM-Pruner**. LLM-Pruner: On the Structural Pruning of Large Language Models | Ma et al. | 2023 | [2305.11627v3](https://arxiv.org/abs/2305.11627v3) | 20
**LLM.int8()**. LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale | Dettmers et al. | 2022 | [2208.07339v2](https://arxiv.org/abs/2208.07339v2) | 20
**LServe**. LServe: Efficient Long-sequence LLM Serving with Unified Sparse Attention | Yang et al. | 2025 | [2502.14866v2](https://arxiv.org/abs/2502.14866v2) | 16
**Medusa**. Medusa: Simple LLM Inference Acceleration Framework with Multiple Decoding Heads | Cai et al. | 2024 | [2401.10774v3](https://arxiv.org/abs/2401.10774v3) | 27
**MpFA**. MpFA: Hardware-Efficient Train-Free QK4V8 FlashAttention Kernels on Blackwell GPUs | Deng et al. | 2026 | [2609.33135v2](https://arxiv.org/abs/2609.33135v2) | 13
**PERP**. PERP: Rethinking the Prune-Retrain Paradigm in the Era of LLMs | Zimmer et al. | 2023 | [2312.15230v4](https://arxiv.org/abs/2312.15230v4) | 32
**Scissorhands**. Scissorhands: Exploiting the Persistence of Importance Hypothesis for LLM KV Cache Compression at Test Time | Liu et al. | 2023 | [2305.17118v2](https://arxiv.org/abs/2305.17118v2) | 23
**ServerlessLLM**. ServerlessLLM: Low-Latency Serverless Inference for Large Language Models | Fu et al. | 2024 | [2401.14351v2](https://arxiv.org/abs/2401.14351v2) | 19
**ShadowKV**. ShadowKV: KV Cache in Shadows for High-Throughput Long-Context LLM Inference | Sun et al. | 2024 | [2410.21465v3](https://arxiv.org/abs/2410.21465v3) | 21
**SmoothQuant**. SmoothQuant: Accurate and Efficient Post-Training Quantization for Large Language Models | Xiao et al. | 2022 | [2211.10438v7](https://arxiv.org/abs/2211.10438v7) | 13
**SnapKV**. SnapKV: LLM Knows What You are Looking for Before Generation | Li et al. | 2024 | [2404.14469v2](https://arxiv.org/abs/2404.14469v2) | 17
**SparseGPT**. SparseGPT: Massive Language Models Can Be Accurately Pruned in One-Shot | Frantar & Alistarh | 2023 | [2301.00774v3](https://arxiv.org/abs/2301.00774v3) | 14
**Speculative Decoding**. Fast Inference from Transformers via Speculative Decoding | Leviathan et al. | 2022 | [2211.17192v2](https://arxiv.org/abs/2211.17192v2) | 13
**Speculative Sampling**. Accelerating Large Language Model Decoding with Speculative Sampling | Chen et al. | 2023 | [2302.01318v1](https://arxiv.org/abs/2302.01318v1) | 11
**StreamingLLM**. Efficient Streaming Language Models with Attention Sinks | Xiao et al. | 2023 | [2309.17453v4](https://arxiv.org/abs/2309.17453v4) | 21
**TurboQuant**. TurboQuant: Online Vector Quantization with Near-optimal Distortion Rate | Zandieh et al. | 2025 | [2504.19874v1](https://arxiv.org/abs/2504.19874v1) | 25
**vLLM**. Efficient Memory Management for Large Language Model Serving with PagedAttention | Kwon et al. | 2023 | [2309.06180v1](https://arxiv.org/abs/2309.06180v1) | 16
**Wanda**. A Simple and Effective Pruning Approach for Large Language Models | Sun et al. | 2023 | [2306.11695v3](https://arxiv.org/abs/2306.11695v3) | 23

## Обучение с подкреплением

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**A3C**. Asynchronous Methods for Deep Reinforcement Learning | Mnih et al. | 2016 | [1602.01783v2](https://arxiv.org/abs/1602.01783v2) | 19
**AlphaZero**. Mastering Chess and Shogi by Self-Play with a General Reinforcement Learning Algorithm | Silver et al. | 2017 | [1712.01815v1](https://arxiv.org/abs/1712.01815v1) | 19
**Augmented Random Search**. Simple random search provides a competitive approach to reinforcement learning | Mania et al. | 2018 | [1803.07055v1](https://arxiv.org/abs/1803.07055v1) | 22
**Constrained Policy Optimization**. Constrained Policy Optimization | Achiam et al. | 2017 | [1705.10528v1](https://arxiv.org/abs/1705.10528v1) | 18
**DDPG**. Continuous control with deep reinforcement learning | Lillicrap et al. | 2015 | [1509.02971v6](https://arxiv.org/abs/1509.02971v6) | 14
**Decision Transformer**. Decision Transformer: Reinforcement Learning via Sequence Modeling | Chen et al. | 2021 | [2106.01345v2](https://arxiv.org/abs/2106.01345v2) | 21
**Double DQN**. Deep Reinforcement Learning with Double Q-learning | Hasselt et al. | 2015 | [1509.06461v3](https://arxiv.org/abs/1509.06461v3) | 13
**DQN**. Playing Atari with Deep Reinforcement Learning | Mnih et al. | 2013 | [1312.5602v1](https://arxiv.org/abs/1312.5602v1) | 9
**Dreamer**. Dream to Control: Learning Behaviors by Latent Imagination | Hafner et al. | 2019 | [1912.01603v3](https://arxiv.org/abs/1912.01603v3) | 20
**DreamerV2**. Mastering Atari with Discrete World Models | Hafner et al. | 2020 | [2010.02193v4](https://arxiv.org/abs/2010.02193v4) | 26
**DreamerV3**. Mastering Diverse Domains through World Models | Hafner et al. | 2023 | [2301.04104v2](https://arxiv.org/abs/2301.04104v2) | 40
**Dueling Networks**. Dueling Network Architectures for Deep Reinforcement Learning | Wang et al. | 2015 | [1511.06581v3](https://arxiv.org/abs/1511.06581v3) | 15
**Eureka RL**. Eureka: Human-Level Reward Design via Coding Large Language Models | Ma et al. | 2023 | [2310.12931v2](https://arxiv.org/abs/2310.12931v2) | 45
**Human Preferences**. Deep reinforcement learning from human preferences | Christiano et al. | 2017 | [1706.03741v4](https://arxiv.org/abs/1706.03741v4) | 17
**IQL**. Offline Reinforcement Learning with Implicit Q-Learning | Kostrikov et al. | 2021 | [2110.06169v1](https://arxiv.org/abs/2110.06169v1) | 13
**MuZero**. Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model | Schrittwieser et al. | 2019 | [1911.08265v2](https://arxiv.org/abs/1911.08265v2) | 21
**Never Give Up**. Never Give Up: Learning Directed Exploration Strategies | Badia et al. | 2020 | [2002.06038v1](https://arxiv.org/abs/2002.06038v1) | 28
**OpenAI Gym**. OpenAI Gym | Brockman et al. | 2016 | [1606.01540v1](https://arxiv.org/abs/1606.01540v1) | 4
**PPO**. Proximal Policy Optimization Algorithms | Schulman et al. | 2017 | [1707.06347v2](https://arxiv.org/abs/1707.06347v2) | 12
**Prioritized Replay**. Prioritized Experience Replay | Schaul et al. | 2015 | [1511.05952v4](https://arxiv.org/abs/1511.05952v4) | 21
**Rainbow**. Rainbow: Combining Improvements in Deep Reinforcement Learning | Hessel et al. | 2017 | [1710.02298v1](https://arxiv.org/abs/1710.02298v1) | 14
**RoboCat**. RoboCat: A Self-Improving Generalist Agent for Robotic Manipulation | Bousmalis et al. | 2023 | [2306.11706v2](https://arxiv.org/abs/2306.11706v2) | 60
**SAC**. Soft Actor-Critic: Off-Policy Maximum Entropy Deep Reinforcement Learning with a Stochastic Actor | Haarnoja et al. | 2018 | [1801.01290v2](https://arxiv.org/abs/1801.01290v2) | 14
**TD3**. Addressing Function Approximation Error in Actor-Critic Methods | Fujimoto et al. | 2018 | [1802.09477v3](https://arxiv.org/abs/1802.09477v3) | 15
**TRPO**. Trust Region Policy Optimization | Schulman et al. | 2015 | [1502.05477v5](https://arxiv.org/abs/1502.05477v5) | 16

## Генерация видео

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**Align Your Latents**. Align your Latents: High-Resolution Video Synthesis with Latent Diffusion Models | Blattmann et al. | 2023 | [2304.08818v2](https://arxiv.org/abs/2304.08818v2) | 44
**Animate Anyone**. Animate Anyone: Consistent and Controllable Image-to-Video Synthesis for Character Animation | Hu et al. | 2023 | [2311.17117v3](https://arxiv.org/abs/2311.17117v3) | 11
**CogVideo**. CogVideo: Large-scale Pretraining for Text-to-Video Generation via Transformers | Hong et al. | 2022 | [2205.15868v1](https://arxiv.org/abs/2205.15868v1) | 15
**CogVideoX**. CogVideoX: Text-to-Video Diffusion Models with An Expert Transformer | Yang et al. | 2024 | [2408.06072v3](https://arxiv.org/abs/2408.06072v3) | 30
**ControlVideo**. ControlVideo: Training-free Controllable Text-to-Video Generation | Zhang et al. | 2023 | [2305.13077v1](https://arxiv.org/abs/2305.13077v1) | 11
**HunyuanVideo**. HunyuanVideo: A Systematic Framework For Large Video Generative Models | Kong et al. | 2024 | [2412.03603v6](https://arxiv.org/abs/2412.03603v6) | 35
**Imagen Video**. Imagen Video: High Definition Video Generation with Diffusion Models | Ho et al. | 2022 | [2210.02303v1](https://arxiv.org/abs/2210.02303v1) | 18
**LaVie**. LAVIE: High-Quality Video Generation with Cascaded Latent Diffusion Models | Wang et al. | 2023 | [2309.15103v2](https://arxiv.org/abs/2309.15103v2) | 19
**Lumiere**. Lumiere: A Space-Time Diffusion Model for Video Generation | Bar-Tal et al. | 2024 | [2401.12945v2](https://arxiv.org/abs/2401.12945v2) | 20
**MagicAnimate**. MagicAnimate: Temporally Consistent Human Image Animation using Diffusion Model | Xu et al. | 2023 | [2311.16498v1](https://arxiv.org/abs/2311.16498v1) | 10
**MonarchRT**. MonarchRT: Efficient Attention for Real-Time Video Generation | Agarwal et al. | 2026 | [2602.12271v1](https://arxiv.org/abs/2602.12271v1) | 30
**Phenaki**. Phenaki: Variable Length Video Generation From Open Domain Textual Description | Villegas et al. | 2022 | [2210.02399v1](https://arxiv.org/abs/2210.02399v1) | 17
**QVD**. QVD: Post-training Quantization for Video Diffusion Models | Tian et al. | 2024 | [2407.11585v2](https://arxiv.org/abs/2407.11585v2) | 10
**SANA-Video 2.5**. SANA-Video 2.5: Scaling Hybrid Linear Attention for Efficient Audio-Video Generation | Chen et al. | 2026 | [2611.37711v1](https://arxiv.org/abs/2611.37711v1) | 31
**Show-1**. Show-1: Marrying Pixel and Latent Diffusion Models for Text-to-Video Generation | Zhang et al. | 2023 | [2309.15818v3](https://arxiv.org/abs/2309.15818v3) | 16
**Step-Video**. Step-Video-T2V Technical Report: The Practice, Challenges, and Future of Video Foundation Model | Ma et al. | 2025 | [2502.10248v3](https://arxiv.org/abs/2502.10248v3) | 36
**StreamDiffusionV2**. StreamDiffusionV2: A Streaming System for Dynamic and Interactive Video Generation | Feng et al. | 2025 | [2511.07399v2](https://arxiv.org/abs/2511.07399v2) | 20
**T2M-GPT**. T2M-GPT: Generating Human Motion from Textual Descriptions with Discrete Representations | Zhang et al. | 2023 | [2301.06052v4](https://arxiv.org/abs/2301.06052v4) | 15
**Text2Video-Zero**. Text2Video-Zero: Text-to-Image Diffusion Models are Zero-Shot Video Generators | Khachatryan et al. | 2023 | [2303.13439v1](https://arxiv.org/abs/2303.13439v1) | 25
**UniAnimate**. UniAnimate: Taming Unified Video Diffusion Models for Consistent Human Image Animation | Wang et al. | 2024 | [2406.01188v1](https://arxiv.org/abs/2406.01188v1) | 14
**VideoCrafter2**. VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diffusion Models | Chen et al. | 2024 | [2401.09047v1](https://arxiv.org/abs/2401.09047v1) | 11
**VideoPoet**. VideoPoet: A Large Language Model for Zero-Shot Video Generation | Kondratyuk et al. | 2023 | [2312.14125v4](https://arxiv.org/abs/2312.14125v4) | 20
**Wan Video**. Wan: Open and Advanced Large-Scale Video Generative Models | Wan et al. | 2025 | [2503.20314v2](https://arxiv.org/abs/2503.20314v2) | 60

## Классические методы и оценка

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**Calibration**. On Calibration of Modern Neural Networks | Guo et al. | 2017 | [1706.04599v2](https://arxiv.org/abs/1706.04599v2) | 14
**CatBoost**. CatBoost: unbiased boosting with categorical features | Prokhorenkova et al. | 2017 | [1706.09516v5](https://arxiv.org/abs/1706.09516v5) | 23
**Deep Double Descent**. Deep Double Descent: Where Bigger Models and More Data Hurt | Nakkiran et al. | 2019 | [1912.02292v1](https://arxiv.org/abs/1912.02292v1) | 24
**DeepLIFT**. Learning Important Features Through Propagating Activation Differences | Shrikumar et al. | 2017 | [1704.02685v2](https://arxiv.org/abs/1704.02685v2) | 9
**Double Descent Regularization**. Optimal Regularization Can Mitigate Double Descent | Nakkiran et al. | 2020 | [2003.01897v2](https://arxiv.org/abs/2003.01897v2) | 31
**Grad-CAM**. Grad-CAM: Visual Explanations from Deep Networks via Gradient-based Localization | Selvaraju et al. | 2016 | [1610.02391v4](https://arxiv.org/abs/1610.02391v4) | 23
**High-Dimensional NTK**. The Neural Tangent Kernel in High Dimensions: Triple Descent and a Multi-Scale Theory of Generalization | Adlam & Pennington | 2020 | [2008.06786v1](https://arxiv.org/abs/2008.06786v1) | 31
**KAN**. KAN: Kolmogorov-Arnold Networks | Liu et al. | 2024 | [2404.19756v5](https://arxiv.org/abs/2404.19756v5) | 50
**Kernel Regression Scaling**. Functional Scaling Laws in Kernel Regression: Loss Dynamics and Learning Rate Schedules | Li et al. | 2025 | [2509.19189v4](https://arxiv.org/abs/2509.19189v4) | 60
**LIME**. "Why Should I Trust You?": Explaining the Predictions of Any Classifier | Ribeiro et al. | 2016 | [1602.04938v3](https://arxiv.org/abs/1602.04938v3) | 10
**Model Selection**. Model Evaluation, Model Selection, and Algorithm Selection in Machine Learning | Raschka | 2018 | [1811.12808v3](https://arxiv.org/abs/1811.12808v3) | 49
**Neural Tangent Kernel**. Neural Tangent Kernel: Convergence and Generalization in Neural Networks | Jacot et al. | 2018 | [1806.07572v4](https://arxiv.org/abs/1806.07572v4) | 19
**Regularisation Survey**. Regularisation in neural networks: a survey and empirical analysis of approaches | Opperman et al. | 2026 | [2601.23131v1](https://arxiv.org/abs/2601.23131v1) | 15
**ResNet Tabular**. Revisiting Deep Learning Models for Tabular Data | Gorishniy et al. | 2021 | [2106.11959v5](https://arxiv.org/abs/2106.11959v5) | 25
**SHAP**. A Unified Approach to Interpreting Model Predictions | Lundberg & Lee | 2017 | [1705.07874v2](https://arxiv.org/abs/1705.07874v2) | 10
**TabNet**. TabNet: Attentive Interpretable Tabular Learning | Arik & Pfister | 2019 | [1908.07442v5](https://arxiv.org/abs/1908.07442v5) | 13
**TabPFN**. TabPFN: A Transformer That Solves Small Tabular Classification Problems in a Second | Hollmann et al. | 2022 | [2207.01848v6](https://arxiv.org/abs/2207.01848v6) | 37
**TabTransformer**. TabTransformer: Tabular Data Modeling Using Contextual Embeddings | Huang et al. | 2020 | [2012.06678v1](https://arxiv.org/abs/2012.06678v1) | 17
**Tabular Diffusion**. Generating and Imputing Tabular Data via Diffusion and Flow-based Gradient-Boosted Trees | Jolicoeur-Martineau et al. | 2023 | [2309.09968v3](https://arxiv.org/abs/2309.09968v3) | 39
**Trees vs Deep Learning**. Why do tree-based models still outperform deep learning on tabular data? | Grinsztajn et al. | 2022 | [2207.08815v1](https://arxiv.org/abs/2207.08815v1) | 33
**UMAP**. UMAP: Uniform Manifold Approximation and Projection for Dimension Reduction | McInnes et al. | 2018 | [1802.03426v3](https://arxiv.org/abs/1802.03426v3) | 63
**Variational Information Bottleneck**. Deep Variational Information Bottleneck | Alemi et al. | 2016 | [1612.00410v7](https://arxiv.org/abs/1612.00410v7) | 19
**XGBoost**. XGBoost: A Scalable Tree Boosting System | Chen & Guestrin | 2016 | [1603.02754v3](https://arxiv.org/abs/1603.02754v3) | 13

## Генеративные модели

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**BigGAN**. Large Scale GAN Training for High Fidelity Natural Image Synthesis | Brock et al. | 2018 | [1809.11096v2](https://arxiv.org/abs/1809.11096v2) | 35
**Conditional GAN**. Conditional Generative Adversarial Nets | Mirza & Osindero | 2014 | [1411.1784v1](https://arxiv.org/abs/1411.1784v1) | 7
**CycleGAN**. Unpaired Image-to-Image Translation using Cycle-Consistent Adversarial Networks | Zhu et al. | 2017 | [1703.10593v7](https://arxiv.org/abs/1703.10593v7) | 18
**DCGAN**. Unsupervised Representation Learning with Deep Convolutional Generative Adversarial Networks | Radford et al. | 2015 | [1511.06434v2](https://arxiv.org/abs/1511.06434v2) | 16
**GAN**. Generative Adversarial Networks | Goodfellow et al. | 2014 | [1406.2661v1](https://arxiv.org/abs/1406.2661v1) | 9
**Glow**. Glow: Generative Flow with Invertible 1x1 Convolutions | Kingma & Dhariwal | 2018 | [1807.03039v2](https://arxiv.org/abs/1807.03039v2) | 15
**Neural ODE**. Neural Ordinary Differential Equations | Chen et al. | 2018 | [1806.07366v6](https://arxiv.org/abs/1806.07366v6) | 19
**Pix2Pix**. Image-to-Image Translation with Conditional Adversarial Networks | Isola et al. | 2016 | [1611.07004v3](https://arxiv.org/abs/1611.07004v3) | 17
**PixelCNN**. Conditional Image Generation with PixelCNN Decoders | Oord et al. | 2016 | [1606.05328v2](https://arxiv.org/abs/1606.05328v2) | 13
**PixelRNN**. Pixel Recurrent Neural Networks | Oord et al. | 2016 | [1601.06759v3](https://arxiv.org/abs/1601.06759v3) | 11
**Progressive GAN**. Progressive Growing of GANs for Improved Quality, Stability, and Variation | Karras et al. | 2017 | [1710.10196v3](https://arxiv.org/abs/1710.10196v3) | 26
**Real NVP**. Density estimation using Real NVP | Dinh et al. | 2016 | [1605.08803v3](https://arxiv.org/abs/1605.08803v3) | 32
**StyleGAN**. A Style-Based Generator Architecture for Generative Adversarial Networks | Karras et al. | 2018 | [1812.04948v3](https://arxiv.org/abs/1812.04948v3) | 12
**StyleGAN2**. Analyzing and Improving the Image Quality of StyleGAN | Karras et al. | 2019 | [1912.04958v2](https://arxiv.org/abs/1912.04958v2) | 21
**StyleGAN3**. Alias-Free Generative Adversarial Networks | Karras et al. | 2021 | [2106.12423v4](https://arxiv.org/abs/2106.12423v4) | 31
**VAE**. Auto-Encoding Variational Bayes | Kingma & Welling | 2013 | [1312.6114v11](https://arxiv.org/abs/1312.6114v11) | 14
**VQ-VAE**. Neural Discrete Representation Learning | Oord et al. | 2017 | [1711.00937v2](https://arxiv.org/abs/1711.00937v2) | 11
**VQ-VAE-2**. Generating Diverse High-Fidelity Images with VQ-VAE-2 | Razavi et al. | 2019 | [1906.00446v1](https://arxiv.org/abs/1906.00446v1) | 15
**VQGAN**. Taming Transformers for High-Resolution Image Synthesis | Esser et al. | 2020 | [2012.09841v3](https://arxiv.org/abs/2012.09841v3) | 52
**WGAN**. Wasserstein GAN | Arjovsky et al. | 2017 | [1701.07875v3](https://arxiv.org/abs/1701.07875v3) | 32
**WGAN-GP**. Improved Training of Wasserstein GANs | Gulrajani et al. | 2017 | [1704.00028v3](https://arxiv.org/abs/1704.00028v3) | 20

## Диффузионные языковые модели

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**Block Diffusion**. Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models | Arriola et al. | 2025 | [2503.09573v3](https://arxiv.org/abs/2503.09573v3) | 28
**D3PM**. Structured Denoising Diffusion Models in Discrete State-Spaces | Austin et al. | 2021 | [2107.03006v3](https://arxiv.org/abs/2107.03006v3) | 33
**DiffuSeq**. DiffuSeq: Sequence to Sequence Text Generation with Diffusion Models | Gong et al. | 2022 | [2210.08933v3](https://arxiv.org/abs/2210.08933v3) | 20
**Diffusion LMs Survey**. A Survey on Diffusion Language Models | Li et al. | 2025 | [2508.10875v3](https://arxiv.org/abs/2508.10875v3) | 26
**Diffusion-LM**. Diffusion-LM Improves Controllable Text Generation | Li et al. | 2022 | [2205.14217v1](https://arxiv.org/abs/2205.14217v1) | 25
**DiffusionBERT**. DiffusionBERT: Improving Generative Masked Language Models with Diffusion Models | He et al. | 2022 | [2211.15029v2](https://arxiv.org/abs/2211.15029v2) | 10
**Discrete Diffusion Guidance**. Unlocking Guidance for Discrete State-Space Diffusion and Flow Models | Nisonoff et al. | 2024 | [2406.01572v4](https://arxiv.org/abs/2406.01572v4) | 55
**Dream**. Dream 7B: Diffusion Large Language Models | Ye et al. | 2025 | [2508.15487v1](https://arxiv.org/abs/2508.15487v1) | 17
**LLaDA**. Large Language Diffusion Models | Nie et al. | 2025 | [2502.09992v3](https://arxiv.org/abs/2502.09992v3) | 33
**LLaDA 2.0**. LLaDA2.0: Scaling Up Diffusion Language Models to 100B | Bie et al. | 2025 | [2512.15745v2](https://arxiv.org/abs/2512.15745v2) | 19
**LLaDA 2.0-Uni**. LLaDA2.0-Uni: Unifying Multimodal Understanding and Generation with Diffusion Large Language Model | AI et al. | 2026 | [2604.20796v1](https://arxiv.org/abs/2604.20796v1) | 25
**LLaDA-V**. LLaDA-V: Large Language Diffusion Models with Visual Instruction Tuning | You et al. | 2025 | [2505.16933v2](https://arxiv.org/abs/2505.16933v2) | 22
**Masked Diffusion**. Simplified and Generalized Masked Diffusion for Discrete Data | Shi et al. | 2024 | [2406.04329v4](https://arxiv.org/abs/2406.04329v4) | 32
**MDLM**. Simple and Effective Masked Diffusion Language Models | Sahoo et al. | 2024 | [2406.07524v2](https://arxiv.org/abs/2406.07524v2) | 49
**Scaling Masked Diffusion**. Scaling up Masked Diffusion Models on Text | Nie et al. | 2024 | [2410.18514v3](https://arxiv.org/abs/2410.18514v3) | 24
**SEDD**. Discrete Diffusion Modeling by Estimating the Ratios of the Data Distribution | Lou et al. | 2023 | [2310.16834v3](https://arxiv.org/abs/2310.16834v3) | 30
**Soft-Masked Noise**. A Cheaper and Better Diffusion Language Model with Soft-Masked Noise | Chen et al. | 2023 | [2304.04746v1](https://arxiv.org/abs/2304.04746v1) | 13
**Sparse-dLLM**. Sparse-dLLM: Accelerating Diffusion LLMs with Dynamic Cache Eviction | Song et al. | 2025 | [2508.02558v2](https://arxiv.org/abs/2508.02558v2) | 12
**Unified Discrete Diffusion**. Unified Discrete Diffusion for Categorical Data | Zhao et al. | 2024 | [2402.03701v2](https://arxiv.org/abs/2402.03701v2) | 32

## Графовые модели

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**Deep Graph Infomax**. Deep Graph Infomax | Veličković et al. | 2018 | [1809.10341v2](https://arxiv.org/abs/1809.10341v2) | 17
**DeepWalk**. DeepWalk: Online Learning of Social Representations | Perozzi et al. | 2014 | [1403.6652v2](https://arxiv.org/abs/1403.6652v2) | 10
**GAT**. Graph Attention Networks | Veličković et al. | 2017 | [1710.10903v3](https://arxiv.org/abs/1710.10903v3) | 12
**GCN**. Semi-Supervised Classification with Graph Convolutional Networks | Kipf & Welling | 2016 | [1609.02907v4](https://arxiv.org/abs/1609.02907v4) | 14
**GIN**. How Powerful are Graph Neural Networks? | Xu et al. | 2018 | [1810.00826v3](https://arxiv.org/abs/1810.00826v3) | 17
**GNN Survey**. Graph Neural Networks: A Review of Methods and Applications | Zhou et al. | 2018 | [1812.08434v6](https://arxiv.org/abs/1812.08434v6) | 26
**Graph Variational Flow Matching**. Variational Flow Matching for Graph Generation | Eijkelboom et al. | 2024 | [2406.04843v2](https://arxiv.org/abs/2406.04843v2) | 30
**Graphormer**. Do Transformers Really Perform Bad for Graph Representation? | Ying et al. | 2021 | [2106.05234v5](https://arxiv.org/abs/2106.05234v5) | 19
**GraphSAGE**. Inductive Representation Learning on Large Graphs | Hamilton et al. | 2017 | [1706.02216v4](https://arxiv.org/abs/1706.02216v4) | 19
**node2vec**. node2vec: Scalable Feature Learning for Networks | Grover & Leskovec | 2016 | [1607.00653v1](https://arxiv.org/abs/1607.00653v1) | 10
**OGB**. Open Graph Benchmark: Datasets for Machine Learning on Graphs | Hu et al. | 2020 | [2005.00687v7](https://arxiv.org/abs/2005.00687v7) | 34
**Relational Inductive Biases**. Relational inductive biases, deep learning, and graph networks | Battaglia et al. | 2018 | [1806.01261v3](https://arxiv.org/abs/1806.01261v3) | 40
**VGAE**. Variational Graph Auto-Encoders | Kipf & Welling | 2016 | [1611.07308v1](https://arxiv.org/abs/1611.07308v1) | 3

## Агенты и инструменты

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**Agent Optimization Survey**. A Survey on the Optimization of Large Language Model-based Agents | Du et al. | 2025 | [2503.12434v2](https://arxiv.org/abs/2503.12434v2) | 35
**Agent-as-a-Judge**. Agent-as-a-Judge: Evaluate Agents with Agents | Zhuge et al. | 2024 | [2410.10934v2](https://arxiv.org/abs/2410.10934v2) | 44
**Generative Agents**. Generative Agents: Interactive Simulacra of Human Behavior | Park et al. | 2023 | [2304.03442v2](https://arxiv.org/abs/2304.03442v2) | 22
**LLM Tool Makers**. Large Language Models as Tool Makers | Cai et al. | 2023 | [2305.17126v2](https://arxiv.org/abs/2305.17126v2) | 23
**MCP-Bench**. MCP-Bench: Benchmarking Tool-Using LLM Agents with Complex Real-World Tasks via MCP Servers | Wang et al. | 2025 | [2508.20453v1](https://arxiv.org/abs/2508.20453v1) | 52
**MemGPT**. MemGPT: Towards LLMs as Operating Systems | Packer et al. | 2023 | [2310.08560v2](https://arxiv.org/abs/2310.08560v2) | 13
**RAGEN**. RAGEN: Understanding Self-Evolution in LLM Agents via Multi-Turn Reinforcement Learning | Wang et al. | 2025 | [2504.20073v2](https://arxiv.org/abs/2504.20073v2) | 39
**Reflexion**. Reflexion: Language Agents with Verbal Reinforcement Learning | Shinn et al. | 2023 | [2303.11366v4](https://arxiv.org/abs/2303.11366v4) | 19
**WebDancer**. WebDancer: Towards Autonomous Information Seeking Agency | Wu et al. | 2025 | [2505.22648v3](https://arxiv.org/abs/2505.22648v3) | 24
**WebSailor**. WebSailor: Navigating Super-human Reasoning for Web Agent | Li et al. | 2025 | [2507.02592v1](https://arxiv.org/abs/2507.02592v1) | 23

## Аудио и речь

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**Frieren Audio**. Frieren: Efficient Video-to-Audio Generation Network with Rectified Flow Matching | Wang et al. | 2024 | [2406.00320v4](https://arxiv.org/abs/2406.00320v4) | 15
**Matcha-TTS**. Matcha-TTS: A fast TTS architecture with conditional flow matching | Mehta et al. | 2023 | [2309.03199v2](https://arxiv.org/abs/2309.03199v2) | 5
**Qwen3-ASR**. Qwen3-ASR Technical Report | Shi et al. | 2026 | [2601.21337v2](https://arxiv.org/abs/2601.21337v2) | 16
**Score-Based Audio**. Audio Generation Through Score-Based Generative Modeling: Design Principles and Implementation | Zhu et al. | 2025 | [2506.08457v2](https://arxiv.org/abs/2506.08457v2) | 96
**Seamless**. Seamless: Multilingual Expressive and Streaming Speech Translation | Communication et al. | 2023 | [2312.05187v1](https://arxiv.org/abs/2312.05187v1) | 145
**Timing-Conditioned Audio**. Fast Timing-Conditioned Latent Audio Diffusion | Evans et al. | 2024 | [2402.04825v3](https://arxiv.org/abs/2402.04825v3) | 14
**Voicebox**. Voicebox: Text-Guided Multilingual Universal Speech Generation at Scale | Le et al. | 2023 | [2306.15687v2](https://arxiv.org/abs/2306.15687v2) | 36

## Временные ряды

Статья | Авторы | Год | arXiv | Страниц PDF
--- | --- | ---: | --- | ---:
**DLinear**. Are Transformers Effective for Time Series Forecasting? | Zeng et al. | 2022 | [2205.13504v3](https://arxiv.org/abs/2205.13504v3) | 15
**Informer**. Informer: Beyond Efficient Transformer for Long Sequence Time-Series Forecasting | Zhou et al. | 2020 | [2012.07436v3](https://arxiv.org/abs/2012.07436v3) | 15
**PatchTST**. A Time Series is Worth 64 Words: Long-term Forecasting with Transformers | Nie et al. | 2022 | [2211.14730v2](https://arxiv.org/abs/2211.14730v2) | 24
**TOTEM**. TOTEM: TOkenized Time Series EMbeddings for General Time Series Analysis | Talukder et al. | 2024 | [2402.16412v2](https://arxiv.org/abs/2402.16412v2) | 33
