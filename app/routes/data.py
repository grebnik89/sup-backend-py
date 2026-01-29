"""
Модуль с эндпоинтами для работы с данными.
Содержит роут /api/data для получения тестовых данных.
"""
from fastapi import APIRouter, Depends, HTTPException # pyright: ignore[reportMissingImports] # pip install fastapi
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

# Импортируем модели и схемы
from app.models import Board, User, Booking
from app.schemas import BoardResponse, UserResponse, BookingResponse
from app.database import get_db

# Создаем роутер
router = APIRouter()
# APIRouter - позволяет группировать эндпоинты
# Префикс будет задан в main.py

@router.get("/data", response_model=List[BoardResponse])
async def get_boards_data(db: AsyncSession = Depends(get_db)):
    """
    Эндпоинт GET /api/data
    Возвращает список всех досок (SUP) из базы данных.
    
    Args:
        db: Асинхронная сессия БД (автоматически инжектится через Depends)
        
    Returns:
        List[BoardResponse]: Список досок в формате JSON
        
    Raises:
        HTTPException: В случае ошибки при запросе к БД
    """
    try:
        # Создаем SQL-запрос через SQLAlchemy
        # select(Board) = SELECT * FROM boards
        stmt = select(Board)
        
        # Выполняем запрос к БД
        # await - т.к. работаем асинхронно
        result = await db.execute(stmt)
        
        # Получаем все записи
        # scalars() - преобразует результат в Python объекты
        # all() - получаем все строки
        boards = result.scalars().all()
        
        # Если таблица пустая, возвращаем пустой список
        if not boards:
            return []
        
        # FastAPI автоматически преобразует список объектов Board в JSON
        # используя схему BoardResponse
        return boards
        
    except Exception as e:
        # В случае ошибки возвращаем 500 статус с описанием
        raise HTTPException(
            status_code=500,
            detail=f"Ошибка при получении данных: {str(e)}"
        )

@router.get("/users", response_model=List[UserResponse])
async def get_users_data(db: AsyncSession = Depends(get_db)):
    """Получить всех пользователей"""
    try:
        result = await db.execute(select(User))
        users = result.scalars().all()
        return users
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/bookings", response_model=List[BookingResponse])
async def get_bookings_data(db: AsyncSession = Depends(get_db)):
    """Получить все бронирования"""
    try:
        result = await db.execute(select(Booking))
        bookings = result.scalars().all()
        return bookings
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))