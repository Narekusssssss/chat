from sqlalchemy import create_engine, Column, Integer, String, Text, Boolean, ForeignKey
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# 1. Настройка базы
DATABASE_URL = "sqlite:///./messenger.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 2. НОВЫЙ способ создания базового класса (специально для новых версий)
class Base(DeclarativeBase):
    pass

# 3. Модели
class User(Base):
    __tablename__ = "users"  # Убедись, что тут ровно по 2 подчеркивания!
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    bio = Column(String, default="No bio")

class Message(Base):
    __tablename__ = "messages"
    id = Column(Integer, primary_key=True, index=True)
    sender_id = Column(Integer, ForeignKey("users.id"))
    text = Column(Text)
    is_edited = Column(Boolean, default=False)

# 4. Создание таблиц
Base.metadata.create_all(bind=engine)