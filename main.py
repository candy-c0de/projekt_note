from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import Session, select

from database import engine, create_db_and_tables
from models import Note, User, UserCreate
from auth import hashing_password, verify_password, create_access_token, get_current_user

app = FastAPI()

# Make SQL
create_db_and_tables()

# Create
@app.post("/")
def create_note(data: Note, current_user: User = Depends(get_current_user)):
    with Session(engine) as session:
        data.owner_id = current_user.id
        session.add(data)
        session.commit()
        session.refresh(data)
        return {"status": "Note got created", "note": data}

# READ
@app.get("/")
def read_note(current_user: User = Depends(get_current_user)):
    with Session(engine) as session:
        statement = select(Note).where(Note.owner_id == current_user.id)
        notes = session.exec(statement).all()
        return notes

# UPDATE
@app.put("/{id_url}")
def update_note(id_url: int, data: Note, current_user: User = Depends(get_current_user)):
    with Session(engine) as session:
        db_note = session.get(Note, id_url)

        if not db_note:
            raise HTTPException(status_code=404, detail="Note not found")
        if db_note.owner_id != current_user.id:
            raise HTTPException(status_code=403, detail="Not authorized")

        db_note.title = data.title
        db_note.note = data.note

        session.add(db_note)
        session.commit()
        session.refresh(db_note)
        return {"status": "Note got updated"}

# DELETE
@app.delete("/{id_url}")
def delete_note(id_url: int, current_user: User = Depends(get_current_user)):
    with Session(engine) as session:
        db_note = session.get(Note, id_url)

        if not db_note:
            raise HTTPException(status_code=404, detail="Note not found")
        if db_note.owner_id != current_user.id:
            raise HTTPException(status_code=403, detail="Not authorized")

        session.delete(db_note)
        session.commit()

        return {"status": "Note got deleted"}

# Register
@app.post("/register")
def register(user: UserCreate):
    with Session(engine) as session:
        existing_user = session.exec(select(User).where(User.username == user.username)).first()
        if existing_user:
            raise HTTPException(status_code=400, detail="Username already exists")

        hashed = hashing_password(user.password)
        db_user = User(username=user.username, password_hashed=hashed)
        session.add(db_user)
        session.commit()
        session.refresh(db_user)

        return {"message": "User got created", "username": db_user.username}

# Login
@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    with Session(engine) as session:
        db_user = session.exec(select(User).where(User.username == form_data.username)).first()

        if not db_user or not verify_password(form_data.password, db_user.password_hashed):
            raise HTTPException(status_code=401, detail="User or Password is incorrect")

        token = create_access_token({"sub": db_user.username})

        return {"access_token": token, "token_type": "bearer"}
