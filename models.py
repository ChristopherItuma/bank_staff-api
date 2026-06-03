from sqlmodel import SQLModel, Field
from db import engine


class Staff(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    branch: str
    postion: str
    level: int | None = Field(default=None)

def create_tables_and_db():
    SQLModel.metadata.create_all(engine)