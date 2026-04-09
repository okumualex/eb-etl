from fastapi import FastAPI
from contextlib import contextmanager
from strawberry.fastapi import GraphQLRouter
from utils.schema import Query
from utils.db import sessionLocal
import strawberry

app = FastAPI()

@contextmanager
def get_db():
    db = sessionLocal()

    try:
        yield db
    finally:    
        db.close()

def get_context():
    with get_db() as db:
        yield {"db": db}


schema = strawberry.Schema(query=Query)

grahphql_app = GraphQLRouter(schema, context_getter=get_context)

app.include_router(grahphql_app, prefix="/graphql")