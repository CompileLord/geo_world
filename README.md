# 🌍 WorldScoup — Backend API

**Образовательная платформа для изучения стран мира**

REST API на Django REST Framework + SQLite с AI-распознаванием стран по фото (Gemini 2.5 Flash).

---

## 🚀 Быстрый старт

```bash
# 1. Активировать виртуальное окружение
source venv/bin/activate

# 2. Установить зависимости (если ещё не установлены)
pip install -r requirements.txt

# 3. Настроить .env
cp .env.example .env
# Вставить GOOGLE_AI_KEY из Google AI Studio

# 4. Миграции
python manage.py migrate

# 5. Загрузить данные о 25 странах
python manage.py load_countries

# 6. Создать суперпользователя
python manage.py createsuperuser

# 7. Запуск сервера
python manage.py runserver
```

---

## 📋 API Endpoints

### Base URL: `/api/v1/`

| Метод | Endpoint | Описание |
|-------|----------|----------|
| GET | `/api/v1/countries/` | Все страны (пагинация, фильтры) |
| GET | `/api/v1/countries/{id}/` | Страна по ID |
| GET | `/api/v1/countries/search/?q={name}` | Поиск по названию |
| GET | `/api/v1/countries/continent/{name}/` | Страны по континенту |
| GET | `/api/v1/countries/top/area/` | Топ-10 по площади |
| GET | `/api/v1/countries/top/population/` | Топ-10 по населению |
| GET | `/api/v1/countries/top/gdp/` | Топ-10 по ВВП |
| GET | `/api/v1/countries/random/` | Случайная страна |
| GET | `/api/v1/continents/` | Список континентов |
| GET | `/api/v1/continents/{name}/` | Континент + страны |
| GET | `/api/v1/country-of-day/` | Страна дня |
| GET | `/api/v1/country-of-day/history/` | История стран дня |
| GET | `/api/v1/photo-of-day/` | Фото дня |
| GET | `/api/v1/photo-of-day/history/` | История фото дня |
| GET | `/api/v1/quiz/random/` | Случайные вопросы |
| POST | `/api/v1/quiz/check/` | Проверить ответ |
| GET | `/api/v1/quiz/types/` | Типы вопросов |
| POST | `/api/v1/ai/recognize/` | AI-распознавание страны |
| GET | `/api/v1/ai/results/` | История распознаваний |
| GET | `/api/v1/ai/results/{id}/` | Результат по ID |

### Документация
- **Swagger UI:** [http://127.0.0.1:8000/api/schema/swagger-ui/](http://127.0.0.1:8000/api/schema/swagger-ui/)
- **ReDoc:** [http://127.0.0.1:8000/api/schema/redoc/](http://127.0.0.1:8000/api/schema/redoc/)
- **Admin:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## 🔑 Учётные данные

| Логин | Пароль |
|-------|--------|
| admin | admin123 |

> ⚠️ Смените пароль в production!

---

## 🛠 Технический стек

- **Django 5.x** + **Django REST Framework**
- **SQLite** — база данных
- **drf-spectacular** — Swagger/OpenAPI документация
- **Gemini 2.5 Flash** — AI распознавание стран по фото
- **Pillow** — обработка изображений

---

## 📁 Структура проекта

```
worldscoup/
├── manage.py
├── .env                          # Секреты
├── requirements.txt
├── tasks.json                    # Прогресс разработки
├── db.sqlite3
├── worldscoup/                   # Конфиг проекта
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── apps/
    ├── countries/                # Страны и континенты
    ├── daily/                    # Страна дня и Фото дня
    ├── quiz/                     # Тесты / Викторины
    └── ai_recognition/           # AI-распознавание стран
```

---

*WorldScoup v1.0 — 2026*
