# Sentiment Bot (Русский язык)

Простой телеграмм бот для анализа тональности:
- FastAPI + HuggingFace Transformers (`cointegrated/rubert-tiny-sentiment-balanced`)
- Telegram Bot (aiogram)
- Docker + Docker Compose
- Конфигурация через `.env`

---

# Запуск API:

    python -m uvicorn api.app:app --reload

# Запуск через docker

    docker-compose up --build 



