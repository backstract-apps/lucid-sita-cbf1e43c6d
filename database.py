

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-18b06dc850364fae9672dab3f90eb835-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU1NDY2NTksInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ2NmQzLWRiMDEtN2YzOS04NDFiLTA2MDBhYzAxYjRhYiJdfSwicnciOnsibnMiOlsiMDE5ZDY2ZDMtZGIwMS03ZjM5LTg0MWItMDYwMGFjMDFiNGFiIl19fSwicmlkIjoiY2E3MTMyMjItNzZjNy00YWFjLWFhZTctZGE3ZTkzYjVhODdlIn0.4R5WXpGh9-iqHCWeNvSeKZDOP2RXC1-x9UAH-ZGATDG-r2lc-TTNbwquYcN-BkNeK_Y7xtgw81Vcpmn9SjMZBw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

