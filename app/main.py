from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"mensagem": "Olá, Docker + FastAPI!"}

@app.get("/saudacao/{name}")
def saudacao(name: str):
    return {"mensagem":f"Olá, {name}"}