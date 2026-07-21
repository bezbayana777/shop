import asyncio
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from database import create_tables, db


@asynccontextmanager
async def lifespan(app: FastAPI):
    print('Creating tables...')
    await create_tables()
    await db()
    print('Tables created successfully!')

    yield

    print('Shutting down...')


app = FastAPI(lifespan=lifespan)

@app.get("/")
async def root():
    return {"message": "Hello World"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)