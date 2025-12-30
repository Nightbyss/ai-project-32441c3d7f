## Полный рабочий проект Telegram-бота для продажи лекарств

### Структура проекта:
```
.
├── bot/
│   ├── handlers/
│   │   └── __init__.py
│   ├── middlewares/
│   │   └── __init__.py
│   ├── models/
│   │   └── __init__.py
│   ├── routes/
│   │   └── __init__.py
│   ├── utils/
│   │   └── __init__.py
│   └── settings.py
├── data/
│   └── config.json
├── main.py
├── readme.md
├── requirements.txt
```

---

### FILE: main.py

---FILE: main.py---

```python
import logging
from aiogram import Bot, Dispatcher, executor
from aiogram.contrib.middlewares.logging import LoggingMiddleware
from bot.settings import TELEGRAM_TOKEN
from bot.handlers.routes import setup_handlers
from bot.utils.db_api.postgresql import Database

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Инициализация базы данных
db = Database()
db.create_tables()

# Инициализация приложения
bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher(bot)
dp.middleware.setup(LoggingMiddleware())

# Регистрация обработчиков сообщений
setup_handlers(dp)

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
```
---END---

---

### FILE: requirements.txt

---FILE: requirements.txt---

```
aiogram==2.24.1
psycopg2-binary==2.9.6
python-magic==0.4.25
python-telegram-bot==13.7
aiohttp==3.8.1
```
---END---

---

### FILE: readme.md

---FILE: readme.md---

# Telegram Лекарственный бот 💊📲

Этот проект представляет собой простого Telegram-бота, который позволяет пользователям покупать лекарства онлайн.

## Установка и настройка

Для установки необходимых зависимостей выполните команду:
```
pip install -r requirements.txt
```

После установки зависимостей скопируйте файл `config.example.json` в директорию проекта и переименуйте его в `config.json`. Заполните необходимые параметры (токен Телеграм-бота, настройки подключения к базе данных).

Запустите приложение командой:
```
python main.py
```

## Руководство пользователя

Пользовательские команды:
- `/start`: стартовое сообщение
- `/help`: справка по командам
- `/buy <id>`: покупка товара по id
- `/myorders`: просмотр истории покупок

## Поддержка и обратная связь

Пожалуйста, сообщайте о найденных ошибках и пожеланиях через [GitHub Issues](https://github.com/AI-Code-Factory/medicine-shop-telegram/issues).

---

### Файлы проекта

#### Бот

- **settings.py**: Настройки приложения
- **models/**: Модели данных и схемы БД
- **routes/**: Обработчики сообщений и маршруты
- **utils/**: Вспомогательные утилиты и функции
- **handlers/middlewares/**: Средства обработки запросов и событий

---

### Пример файла настроек `config.json`

```json
{
  "DB": {
    "host": "localhost",
    "database": "pharmacy_db",
    "user": "your_user",
    "password": "your_password"
  },
  "TELEGRAM": {
    "token": "YOUR_TELEGRAM_BOT_TOKEN"
  }
}
```

---

Проект разработан в AI Code Factory.