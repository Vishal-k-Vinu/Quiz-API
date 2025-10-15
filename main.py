from fastapi import FastAPI ,HTTPException ,Depends
from pydantic import BaseModel
from typing import List , Annotated
from database import engine , sessionlocal
from sqlalchemy.orm import Session
import models

app = FastAPI()

# create all table and column in postgres
models.Base.metadata.create_all(bind=engine)

class choicebase(BaseModel):
    choice_txt:str
    is_correct:bool

class questionbase(BaseModel):
    question_txt:str
    choices:list[choicebase]

def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close

db_dependency = Annotated[Session , Depends(get_db)]

@app.get("/questions/{question_id}")
async def readquestion(question_id:int , db:db_dependency):
    result = db.query(models.questions).filter(models.questions.id == question_id).first()
    if not result:
        raise HTTPException(status_code=404 , detail="Question not found !")
    return result

@app.get("/choices/{question_id}")
async def read_choices(question_id : int , db : db_dependency):
    result = db.query(models.choices).filter(models.choices.question_id == question_id).all()
    if not result:
        raise HTTPException(status_code=404 , detail="choice not found !")
    return result  


@app.post ("/questions/")
async def createquestions(question:questionbase , db:db_dependency):
    db_question = models.questions(question_txt=question.question_txt)
    db.add(db_question)
    db.commit()
    db.refresh(db_question)
    for choice in question.choices:
        db_choice = models.choices(choice_txt=choice.choice_txt , is_correct = choice.is_correct , question_id = db_question.id)
        db.add(db_choice)
        db.commit()



