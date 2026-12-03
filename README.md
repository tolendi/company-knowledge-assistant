# Company Knowledge Assistant

## Описание проекта

Company Knowledge Assistant — локальный RAG-ассистент для поиска информации в документах и генерации ответов на основе найденного контекста.

Проект имитирует корпоративного AI-ассистента, который помогает сотрудникам находить информацию в базе знаний без необходимости вручную изучать большое количество документов.

## Бизнес-проблема

Поиск информации в корпоративной документации занимает время, а обычные языковые модели могут предоставлять недостоверные ответы без учета внутренних документов компании.

Проект направлен на решение этой проблемы с помощью Retrieval-Augmented Generation (RAG).

## Планируемые возможности

- Загрузка и обработка PDF-документов.
- Извлечение текста и метаданных.
- Разбиение текста на фрагменты.
- Генерация эмбеддингов.
- Хранение данных в векторной базе.
- Семантический поиск.
- Генерация ответов на основе найденного контекста.
- Указание источников и подтверждающих цитат.
- Отказ от ответа при недостатке информации.
- Оценка качества поиска и генерации.
- Пользовательский интерфейс Streamlit.

## Технологии

- Python
- PyMuPDF
- Sentence Transformers
- multilingual-e5-small
- ChromaDB
- NumPy
- Bionic / Qwen3-4B
- Streamlit
- Pandas
- Pytest
- GitHub Actions

## Статус проекта

В разработке.

---

## English

### Project Overview

Company Knowledge Assistant is a local RAG-based assistant designed to retrieve information from documents and generate context-grounded answers.

The project simulates a corporate AI assistant that helps employees find information in a knowledge base.

### Business Problem

Searching corporate documentation is time-consuming, while standalone language models may generate inaccurate answers without access to internal documents.

This project addresses the problem using Retrieval-Augmented Generation (RAG).

### Planned Features

- PDF document loading and processing.
- Text and metadata extraction.
- Text chunking and embedding generation.
- Vector database storage.
- Semantic search.
- Context-grounded answer generation.
- Source citations and supporting quotations.
- Answer refusal when information is insufficient.
- Retrieval and generation quality evaluation.
- Streamlit user interface.

### Project Status

Under development.
