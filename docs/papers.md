# Коллекция статей

Подборка охватывает несколько направлений машинного обучения. Критерии отбора — доступный текстовый PDF, первичное описание метода и возможность задать сопоставимые вопросы по нескольким работам. Год соответствует первой отправке на arXiv. Ссылки ведут на конкретные версии из эксперимента. Это авторская подборка без ранжирования по числу цитирований.

| Метод | Публикация | Авторы и год | Тема |
| --- | --- | --- | --- |
| Transformer | [Attention Is All You Need](https://arxiv.org/abs/1706.03762v7) | Vaswani et al., 2017 | Язык |
| BERT | [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](https://arxiv.org/abs/1810.04805v2) | Devlin et al., 2018 | Язык |
| RAG | [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401v4) | Lewis et al., 2020 | Язык |
| LoRA | [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685v2) | Hu et al., 2021 | Адаптация |
| QLoRA | [QLoRA: Efficient Finetuning of Quantized LLMs](https://arxiv.org/abs/2305.14314v1) | Dettmers et al., 2023 | Адаптация |
| ResNet | [Deep Residual Learning for Image Recognition](https://arxiv.org/abs/1512.03385v1) | He et al., 2015 | Зрение |
| ViT | [An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale](https://arxiv.org/abs/2010.11929v2) | Dosovitskiy et al., 2020 | Зрение |
| CLIP | [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/abs/2103.00020v1) | Radford et al., 2021 | Зрение |
| GAN | [Generative Adversarial Networks](https://arxiv.org/abs/1406.2661v1) | Goodfellow et al., 2014 | Генерация |
| DDPM | [Denoising Diffusion Probabilistic Models](https://arxiv.org/abs/2006.11239v2) | Ho et al., 2020 | Генерация |
| LDM | [High-Resolution Image Synthesis with Latent Diffusion Models](https://arxiv.org/abs/2112.10752v2) | Rombach et al., 2021 | Генерация |
| Adam | [Adam: A Method for Stochastic Optimization](https://arxiv.org/abs/1412.6980v9) | Kingma & Ba, 2014 | Оптимизация |

Идентификаторы, версии и контрольные суммы записаны в [papers.json](../papers.json). Скрипт [fetch_papers.py](../fetch_papers.py) делает последовательные запросы и повторно использует кэш. В репозитории нет исходных PDF. Учитывайте [условия использования материалов arXiv](https://info.arxiv.org/help/api/tou.html).

Для опытов со своими данными выберите **Добавить файл**. Произвольные загруженные работы тоже индексируются. Название для них берётся из имени файла.
