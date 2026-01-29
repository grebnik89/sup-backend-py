"""
Pydantic схемы для валидации и сериализации данных.
Используются для:
1. Валидации входных данных в запросах
2. Сериализации выходных данных в ответах
"""
from pydantic import BaseModel, ConfigDict # pyright: ignore[reportMissingImports]
from datetime import date, datetime
from typing import Optional

# Схема для ответа с данными о доске
class BoardResponse(BaseModel):
    
    #Схема для отображения данных о доске в ответах API
    # Указываем поля, которые будут в ответе
    id: int
    name: str
    description: Optional[str] = None
    price_per_day: int
    is_active: bool
    
    # Конфигурация Pydantic
    model_config = ConfigDict(from_attributes=True)
    # from_attributes=True - позволяет создавать схему из SQLAlchemy модели

# Можно добавить другие схемы позже
class UserResponse(BaseModel):
    id: int
    phone: str
    name: str
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)

class BookingResponse(BaseModel):
    id: int
    user_id: int
    board_id: int
    start_date: date
    end_date: date
    status: str
    total_price: int
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)