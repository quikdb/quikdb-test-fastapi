import os
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"app": "quikdb-test-fastapi", "status": "ok"}

@app.get("/health")
def health():
    return {"status": "ok"}
