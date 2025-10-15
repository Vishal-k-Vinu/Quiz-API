from sqlalchemy import Boolean ,ForeignKey ,Integer ,String ,Column
from database import Base

class questions(Base):
    __tablename__ = 'questions'

    id = Column(Integer , primary_key=True , index=True)
    question_txt = Column(String , index=True)

class choices(Base):
    __tablename__ = 'choices'

    id = Column(Integer , primary_key=True , index=True)
    choice_txt = Column(String , index=True)
    is_correct = Column(Boolean , default=False)
    question_id = Column(Integer , ForeignKey("questions.id"))
