from fastapi import FastAPI

from . import store
from .models import Forum

# build variant 2
app = FastAPI(title="Forum service", version="0.1.2")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/forums")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/forums")
def create(item: Forum):
    store.add(item.name)
    return item
