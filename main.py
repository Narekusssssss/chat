from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
import database as db_mod

# Создаем приложение (обязательно маленькими буквами и без отступов)
app = FastAPI()

# Подключение к БД
def get_db():
    db = db_mod.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_index():
    return FileResponse('index.html')

@app.post("/register")
def register(username: str, db: Session = Depends(get_db)):
    user = db.query(db_mod.User).filter(db_mod.User.username == username).first()
    if user:
        return {"id": user.id, "username": user.username}
    new_user = db_mod.User(username=username)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"id": new_user.id, "username": new_user.username}

@app.get("/messages")
def get_msgs(db: Session = Depends(get_db)):
    return db.query(db_mod.Message).all()

@app.post("/messages")
def send_msg(sender_id: int, text: str, db: Session = Depends(get_db)):
    msg = db_mod.Message(sender_id=sender_id, text=text)
    db.add(msg)
    db.commit()
    return {"status": "sent"}