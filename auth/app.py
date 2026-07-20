from fastapi import FastAPI, APIRouter
from api.v1.auth import login, check_access
from contextlib import asynccontextmanager
from database.core.session import db_conn

@asynccontextmanager
async def on_startup(app):
    await db_conn.init_models()
    yield

app = FastAPI(lifespan = on_startup)

auth = APIRouter(prefix = "/api/v1", tags = ["Auth"])
auth.add_api_route(path = "/auth", endpoint = login, methods = ["POST"])
auth.add_api_route(path = "/access", endpoint = check_access, methods = ["GET"])

app.include_router(auth)