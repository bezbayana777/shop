
from contextlib import asynccontextmanager

import uvicorn

from dotenv import load_dotenv
from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from brands.routers.brands import brands_router
from database import  db
from products.router import products_router
from users.routers.user import user_router

load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    print('Creating tables...')
    await db()
    print('Tables created successfully!')

    yield

    print('Shutting down...')

origins = [
    "http://localhost:5173",  # Стандартный порт Vite
    "http://localhost:3000",  # Стандартный порт Create React App / Next.js
]

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(products_router, prefix="/products")
app.include_router(brands_router, prefix="/brands")
app.include_router(user_router, prefix="/users")


@app.get("/")
async def root():
    return {"message": "Hello World"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)