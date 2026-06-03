from sqlmodel import create_engine

db_url="postgresql://postgres:Devszn9098#@localhost:9098/uba-bank"

engine = create_engine(db_url, echo=True)