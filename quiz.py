from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from typing import List

app=FastAPI()

class Question(BaseModel):
    question:str
    option:List[str]
    correct_answer:str

class Quiz(BaseModel):
    title:str
    questions:List[Question]

class SubmitAnswer(BaseModel):
    answer:List[str]

quizes=[]

@app.post("/quiz")

def create_quiz(quiz:Quiz):
    quiz_data=quiz.dict()
    quiz_id=len(quizes)

    quizes.append({
        "id":quiz_id,
        "title":quiz_data["title"],
        "questions":quiz_data["questions"]
    })

    return{
        "message":"Quiz created",
        "quiz_id":quiz_id
    }

@app.get("/getquiz")

def quiz():
    return{
        "message":"quiz",
        "quiz":quizes
    }

@app.get("/getquiz/{quiz_id}")

def byid(quiz_id:int):

    if quiz_id>=len(quizes):
        raise HTTPException(status_code=404,detail="Quiz not found")
    
    return quizes[quiz_id]

@app.delete("/deletequiz/{quiz_id}")

def deletequiz(quiz_id:int):
    if quiz_id>=len(quizes):
        raise HTTPException(status_code=404,detail="not found")
    
    for quiz in quizes:
        if quiz["id"]==quiz_id: 
            quizes.remove(quiz)
            return{
                "message":"quiz removed"
            }
        
@app.post("/quiz/{quiz_id}/sumbit")
def submit(quiz_id:int,data:SubmitAnswer):
    if quiz_id>=len(quizes):
        raise HTTPException(status_code=404,detail="Quiz not found")
    quiz=quizes[quiz_id]
    questions=quiz["questions"]
    score=0
    for i in range(len(questions)):

        correct=questions[i]["correct_answer"]

        if i<len(data.answer)and data.answer[i]==correct:
            score+=1

    return{
        "quiz_title":quiz["title"],
        "total_questions":len(questions),
        "score":score
    }