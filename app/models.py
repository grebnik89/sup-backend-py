"""
SQLAlchemy модели для таблиц базы данных.
Каждый класс соответствует таблице в БД.
"""
from sqlalchemy import Column, Integer, String, Date, Boolean, ForeignKey, TIMESTAMP
from sqlalchemy.sql import func
from app.database import Base

# Модель для таблицы users
class User(Base):
    __tablename__ = "users"  # Название таблицы в БД
    
    # Поля таблицы
    id = Column(Integer, primary_key=True, index=True)
    # primary_key=True - первичный ключ
    # index=True - создает индекс для быстрого поиска
    
    phone = Column(String(20), unique=True, nullable=False, index=True)
    # String(20) - VARCHAR(20) в PostgreSQL
    # unique=True - уникальное значение
    # nullable=False - NOT NULL
    # index=True - индекс для быстрого поиска по телефону
    
    name = Column(String(100), nullable=False)
    
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    # TIMESTAMP с часовым поясом
    # server_default=func.now() - значение по умолчанию (текущее время сервера БД)

# Модель для таблицы boards
class Board(Base):
    __tablename__ = "boards"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(String)  # TEXT в PostgreSQL
    price_per_day = Column(Integer, nullable=False)
    is_active = Column(Boolean, default=True)
    # Boolean - TRUE/FALSE в PostgreSQL
    # default=True - значение по умолчанию

# Модель для таблицы bookings
class Booking(Base):
    __tablename__ = "bookings"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Внешние ключи
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))
    board_id = Column(Integer, ForeignKey("boards.id", ondelete="CASCADE"))
    # ForeignKey - связь с другой таблицей
    # ondelete="CASCADE" - при удалении пользователя/доски удаляются связанные бронирования
    
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    status = Column(String(20), default="pending")
    total_price = Column(Integer, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())

# Модель для таблицы payments
class Payment(Base):
    __tablename__ = "payments"
    
    id = Column(Integer, primary_key=True, index=True)
    booking_id = Column(Integer, ForeignKey("bookings.id", ondelete="CASCADE"))
    amount = Column(Integer, nullable=False)
    status = Column(String(20), default="pending")
    payment_method = Column(String(50))
    payment_intent_id = Column(String(100))
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())