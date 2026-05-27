

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-c5065ae51ad14960b2d279ffcb974756-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzk4NzA0OTAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWU2ODhjLTUzMDEtNzI1Yi1hOWU0LWRhNzUzODQwNzMyZCJdfSwicnciOnsibnMiOlsiMDE5ZTY4OGMtNTMwMS03MjViLWE5ZTQtZGE3NTM4NDA3MzJkIl19fSwicmlkIjoiMzdhN2MxOGYtNjUyYi00NjNiLWE1MDAtMzliMzFlMDQ4N2Y1In0.VKz68J-KVAoJUpbpKRu733HIl05P7MAQmDbB13w01uVl_8xyvkoih7nPyK0TXoOxAdsT1xzadSy8aISeC_VJDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

