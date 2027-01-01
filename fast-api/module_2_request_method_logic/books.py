from fastapi import FastAPI

BOOKS = [
    {}
]

app = FastAPI()

@app.get("/api-endpoint")
async def first_api():
    return {"message": "Hello. Welcome to Blue's World."}

