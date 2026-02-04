

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-7d6a6f258ee743768768dc551b55d877-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzAxODYwNzQsInAiOnsicm9hIjp7Im5zIjpbIjYzMzMyNTdmLTc0NWYtNDQ5YS04ZDFjLWI4YWY0MmJmYTEyZiJdfSwicnciOnsibnMiOlsiNjMzMzI1N2YtNzQ1Zi00NDlhLThkMWMtYjhhZjQyYmZhMTJmIl19fSwicmlkIjoiZjczNjQ1MjEtNWViNS00NmEyLWE2NzEtMTE3ODI0NDMwMjY1In0.pWXFLLFo9OaCPKyNWWYzzKZTI-hxfKtZWB44HX82QrmWhm2P5LaQTS0pCIRycS5aZWcn-MsFMhpNor3eiyfMBQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

