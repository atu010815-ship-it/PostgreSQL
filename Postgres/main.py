import os

import psycopg2
from dotenv import load_dotenv


def get_env(name):
    """Return an environment value, trimming whitespace and trailing commas."""
    value = os.getenv(name)
    if value is None:
        raise ValueError(f"Не задана переменная окружения {name}")
    return value.strip().rstrip(",").strip()


def main():
    connection = None
    cursor = None

    try:
        load_dotenv()

        connection = psycopg2.connect(
            host=get_env("DB_HOST"),
            port=int(get_env("DB_PORT")),
            dbname=get_env("DB_NAME"),
            user=get_env("DB_USER"),
            password=get_env("DB_PASSWORD"),
        )
        print("Подключение к базе данных установлено.")
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM users")

        rows = cursor.fetchall()
        if not rows:
            print("Запрос выполнен, строк нет.")
        for row in rows:
            print(row)

    except Exception as error:
        print(f"Ошибка при подключении или чтении из базы данных: {error}")

    finally:
        if cursor is not None:
            try:
                cursor.close()
            except psycopg2.Error as error:
                print(f"Ошибка при закрытии курсора: {error}")

        if connection is not None:
            try:
                connection.close()
                print("Соединение с базой данных закрыто.")
            except psycopg2.Error as error:
                print(f"Ошибка при закрытии соединения: {error}")


if __name__ == "__main__":
    main()
