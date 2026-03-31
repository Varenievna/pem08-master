# 🔍 Мониторинг конкурентов - AI Ассистент

MVP приложение для анализа конкурентной среды с поддержкой мультимодальности (текст и изображения).

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o-purple.svg)

## 📋 Описание

Приложение позволяет:
- **Анализировать текст конкурентов** — структурированная аналитика: сильные/слабые стороны, УТП, рекомендации, резюме
- **Анализировать изображения** — описание, инсайты, оценка визуального стиля, оценка дизайна и потенциала анимации, рекомендации
- **Парсить сайты** — Selenium открывает страницу в Chrome (headless), делает скриншот, извлекает текст страницы и передаёт скриншот + текст в AI для анализа
- **Хранить историю** — последние 10 запросов (`history.json`)

## 🚀 Быстрый старт

### 1. Установка зависимостей

Перейдите в корень проекта (папка с `requirements.txt` и `run.py`):

```bash
# Создайте виртуальное окружение
python3 -m venv .venv

# Активируйте окружение
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Настройка переменных окружения

Создайте файл `.env` в корне (шаблон — `env.example.txt`):

- `OPENAI_API_KEY` или `PROXY_API_KEY` (fallback)
- `OPENAI_MODEL` / `OPENAI_VISION_MODEL` (опционально)
- `PARSER_TIMEOUT` — таймаут загрузки страницы в секундах (по умолчанию 30)
- `API_HOST` / `API_PORT` (опционально)

Логика провайдера AI: приоритет у `OPENAI_API_KEY`, иначе `PROXY_API_KEY`; без ключей AI-запросы вернут ошибку.

### 3. Запуск backend и веб-интерфейса

Из корня проекта:

```bash
python run.py
```

или:

```bash
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

Открыть в браузере: http://localhost:8000  
Документация API: http://localhost:8000/docs

**Парсинг сайтов:** нужен установленный Google Chrome (используются Selenium и ChromeDriver через `webdriver-manager`). Часть сайтов может отдавать 403/блокировки для автоматизированных браузеров — это ограничение на стороне сайта, а не отказ Selenium.

### 4. Desktop-приложение (опционально)

Сначала запустите backend (`python run.py`). Затем:

```bash
cd desktop
pip install -r requirements.txt
python main.py
```

Сборка исполняемого файла: `cd desktop && python build.py`  
(на Windows — `CompetitorMonitor.exe` в `desktop/dist/`, на macOS — `CompetitorMonitor.app`).

Подробнее: `desktop/README.md`.

## 📁 Структура проекта

```
├── backend/
│   ├── main.py                 # FastAPI
│   ├── config.py
│   ├── models/schemas.py
│   └── services/
│       ├── openai_service.py
│       ├── parser_service.py   # Selenium + Chrome
│       └── history_service.py
├── frontend/                   # Веб UI (отдаётся через /static)
├── desktop/                    # PyQt6-клиент к тому же API
│   ├── main.py
│   ├── api_client.py
│   ├── build.py
│   └── README.md
├── run.py                      # Запуск uvicorn с выводом настроек
├── requirements.txt
├── env.example.txt
├── history.json                # Создаётся автоматически
├── docs.md
└── README.md
```

## 🔧 API (кратко)

| Метод | Описание |
|-------|----------|
| `POST /analyze_text` | Анализ текста (мин. 10 символов) |
| `POST /analyze_image` | Загрузка изображения (PNG, JPG, GIF, WEBP) |
| `POST /parse_demo` | URL → Selenium (снимок + текст) → AI-анализ |
| `GET /history` | Последние записи истории |
| `DELETE /history` | Очистка истории |

## 🛠️ Технологии

- **Backend:** FastAPI, Pydantic, Uvicorn  
- **AI:** OpenAI-совместимый API (в т.ч. ProxyAPI)  
- **Frontend:** HTML, CSS, JS  
- **Парсинг:** Selenium 4, Chrome, webdriver-manager  
- **Desktop:** PyQt6, requests

В `requirements.txt` также указаны `beautifulsoup4`, `lxml`, `httpx` — в текущем коде парсинга страниц для `/parse_demo` они не используются (парсер — Selenium).

## 📖 Документация API

- Swagger: http://localhost:8000/docs  
- Подробнее: [docs.md](docs.md)

## ⚠️ Требования

- Python 3.9+  
- Ключ API для выбранного AI-провайдера  
- Chrome для функции парсинга URL  
- Сеть для AI и загрузки страниц

## 📝 Лицензия

MIT License
