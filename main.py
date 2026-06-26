import uvicorn as uvicorn
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import random

app = FastAPI()
app.mount("/static", StaticFiles(directory="."), name="static")

secret_number = random.randint(1, 25)

class GuessRequest(BaseModel):
    number: int

@app.get("/")
def root():
    with open("index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.post("/guess")
def guess(request: GuessRequest):
    global secret_number
    number = request.number
    diff = number - secret_number

    if diff == 0:
        secret_number = random.randint(1, 25)
        return {"result": "Угадали! Начинаем снова"}
    if diff > 0: return {"result": "Слишком большое"}
    if diff < 0: return {"result": "Слишком маленькое"}


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)