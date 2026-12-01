from sqlmodel import Field, SQLModel

class Note(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str
    note: str
    owner_id: int | None = Field(default=None, foreign_key="user.id")


class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    username: str = Field(index=True, unique=True)
    password_hashed: str


class UserCreate(SQLModel):
    username: str
    password: str