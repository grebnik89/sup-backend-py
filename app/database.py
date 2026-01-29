"""
Модуль для подключения к базе данных PostgreSQL.
Содержит настройку асинхронного движка и сессий.
"""
import os
from dotenv import load_dotenv # pyright: ignore[reportMissingImports] # предварительно ставим через pip install dotenv
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv() # подгружаем данные из .env

DATABASE_URL = os.getenv("DATABASE_URL", "").replace("postgresql://", "postgresql+asyncpg://") # Получаем URL базы данных из переменных окружения, asyncpg - драйвер для асинхронной работы с PostgreSQL

# Создаем асинхронный движок для подключения к БД
# echo=True - выводит все SQL-запросы в консоль (отлично для дебага!)
engine = create_async_engine(
    DATABASE_URL,
    echo=True,  # В продуктиве ставим False
    # pool_size=20,    # Размер пула соединений (можно настроить позже)
    # max_overflow=10, # Максимальное количество соединений сверх pool_size
)

# Создаем фабрику сессий
# AsyncSession - класс для асинхронных сессий
# expire_on_commit=False - объекты не сбрасываются после коммита
AsyncSessionLocal = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)

# Базовый класс для моделей SQLAlchemy
Base = declarative_base()

# Dependency для FastAPI (будет использоваться в эндпоинтах)
async def get_db():
    """
    Генератор сессий БД для внедрения зависимостей в эндпоинты.
    Каждый запрос получает свою сессию, которая автоматически закрывается.
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session # Отдаем сессию в эндпоинт
        finally:
            await session.close() # Всегда закрываем сессию после использования