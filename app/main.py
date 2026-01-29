"""
Главный модуль FastAPI приложения.
Создает и настраивает приложение, подключает роутеры.
"""
from fastapi import FastAPI # pyright: ignore[reportMissingImports]
from fastapi.middleware.cors import CORSMiddleware # pyright: ignore[reportMissingImports]

# Импортируем роутер
from app.routes import data

# Создаем экземпляр FastAPI приложения
app = FastAPI(
    title="SUP Rental API",  # Название API (отображается в документации)
    description="API для аренды SUP досок",  # Описание
    version="0.1.0",  # Версия API
    docs_url="/docs",  # URL для Swagger документации (http://localhost:8000/docs)
    redoc_url="/redoc",  # URL для ReDoc документации
)

# Настраиваем CORS (Cross-Origin Resource Sharing)
# Позволяет фронтенду на другом порту/домене обращаться к API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Домен фронтенда (Next.js/React)
    allow_credentials=True,  # Разрешить куки
    allow_methods=["*"],  # Разрешить все HTTP методы (GET, POST, etc.)
    allow_headers=["*"],  # Разрешить все заголовки
)

# Подключаем роутеры
app.include_router(
    data.router,  # Роутер из модуля data
    prefix="/api",  # Префикс для всех эндпоинтов в этом роутере
    tags=["data"],  # Тег для группировки в документации
)

# Корневой эндпоинт
@app.get("/")
async def root():
    """
    Корневой эндпоинт.
    Возвращает информацию о API.
    """
    return {
        "message": "Добро пожаловать в SUP Rental API!",
        "docs": "Документация доступна по адресу /docs",
        "api": "Доступные эндпоинты: /api/data, /api/users, /api/bookings",
    }

# Эндпоинт для проверки здоровья приложения
@app.get("/health")
async def health_check():
    """
    Проверка здоровья приложения.
    Используется для мониторинга.
    """
    return {"status": "healthy", "service": "sup-rental-api"}