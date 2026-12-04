from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

class Tea(BaseModel):
    id: int
    name: str
    origin: str

teas:List[Tea] = []


@app.get("/")
def home():
    return {"message": "Hello World"}

@app.get("/teas")
def get_teas():
    return teas

@app.post("/teas")
def create_tea(tea: Tea):
    teas.append(tea)
    return tea

@app.get("/teas/{tea_id}")
def get_tea(tea_id: int):
    return teas[tea_id]

@app.put("/teas/{tea_id}")
def update_tea(tea_id: int, tea: Tea):
    teas[tea_id] = tea
    return teas[tea_id]

@app.delete("/teas/{tea_id}")
def delete_tea(tea_id: int):
    teas.pop(tea_id)
    return teas