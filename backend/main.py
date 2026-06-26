from fastapi import FastAPI
import os
from dotenv import load_dotenv
import uvicorn
from contextlib import asynccontextmanager
from src.services.database_service import db_manager
from Routes.route import router
from dotenv import load_dotenv

load_dotenv(override=True)

@asynccontextmanager
async def lifespan(app: FastAPI):
    db_manager.initialize(connection_string = os.getenv("DB_URL"))
    print("Database initialized")

    yield

    db_manager.close()
    print("Database connections closed")


app = FastAPI(lifespan=lifespan)

app.include_router(router)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)