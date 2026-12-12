# PostgreSQL users reader

Небольшой Python-скрипт подключается к PostgreSQL, выполняет запрос `SELECT * FROM users` и выводит полученные строки в консоль.

## Требования

- Python 3
- Доступный сервер PostgreSQL
- База данных и таблица `users`

## Установка

Откройте PowerShell в папке проекта и создайте виртуальное окружение:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Установите зависимости:

```powershell
pip install -r requirements.txt
```

## Настройка подключения

Скопируйте пример конфигурации в `.env`:

```powershell
Copy-Item .env.example .env
```

Откройте `.env` и укажите параметры своей базы данных:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=test
DB_USER=postgres
DB_PASSWORD=your_password
```

Замените `your_password` на пароль пользователя PostgreSQL. Не публикуйте `.env` и не добавляйте реальные пароли в репозиторий.

## Запуск

```powershell
python main.py
```

После успешного подключения скрипт сообщает о подключении, выводит строки из `users` (или сообщает, что строк нет), а затем закрывает соединение. При ошибке подключения или запроса сообщение об ошибке выводится в консоль.
