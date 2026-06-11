

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-7c6a539855f245cf821e35421f976839-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODExNDM3MDcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWViNDcwLTE2MDEtNzVlZi1iN2JiLWNkYTQ3OGE0NTY4OSJdfSwicnciOnsibnMiOlsiMDE5ZWI0NzAtMTYwMS03NWVmLWI3YmItY2RhNDc4YTQ1Njg5Il19fSwicmlkIjoiMDIzZGI4MDYtOWE3Ny00NGQzLWI1NzYtMDU4MjFhMzY5YTQzIn0.yv4yemlynhz7oA1W7BOi4OKyw2knoIp0FlsaUOUTdUvpG9dsTHFO9zQGKbTZn6Cq3sGevlc4XkslqKGznTdeBw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

