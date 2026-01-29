# SUP rental API

Для запуска необходимо установить зависимости:
```bash
cd project-dir
python3 -m venv venv # если нет venv - ставим
source venv/bin/activate
pip install -r requirements.txt
deactivate
```

Также убедиться, что доступна база данных и есть строка подключения в .env файле. Пример:
```bash
DATABASE_URL=postgresql://user:password@host:PORT/db_name
```