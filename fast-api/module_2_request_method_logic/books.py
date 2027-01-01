from fastapi import FastAPI

BOOKS = [
    {"title": "Title One", "author": "Blue", "category": "design & development" },
    {"title": "Title Two", "author": "Author Two", "category": "history" },
    {"title": "Title Three", "author": "Author Three", "category": "science" },
    {"title": "Title Four", "author": "Author Four", "category": "mathematics" },
    {"title": "Title Five", "author": "Author Five", "category": "science" },
    {"title": "Title Six", "author": "Author Two", "category": "mathematics" }
]

app = FastAPI()

@app.get("/api-endpoint")
async def blues_world_introduction():
    return {"message": "Hello. Welcome to Blue's World."}


@app.get("/books")
async def read_all_books():
    return BOOKS
