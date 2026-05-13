from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from typing import List

app=FastAPI()

class Expanse(BaseModel):
    type:str
    amount:int
    categary:str
    month:str

expanse=[]

@app.post("/add")

def Trasaction(data:Expanse):
    if data.type!="income" or data.type!="expanse"
        raise HTTPException(status_code=404,detail="not found")
    expanses=data.dict()
    e_id=len(expanse)
    expanse.append({
        "id":e_id,
        "type":expanses["type"],
        "amount":expanses["amount"],
        "categary":expanses["category"],
        "month":expanses["month"]
    })
    return{
        "message":"successfull",
        "Expanse_id":e_id
    }
@app.get("/got")
def get_exp():
    return{
        "total_data":len(expanse),
        "expenses":expanse
    }

@app.get("/expense/{expense_id}")
def get_single(expense_id:int):
    if expense_id>=len(expanse):
        raise HTTPException(status_code=404,detail="not found")
    return expanse[expense_id]