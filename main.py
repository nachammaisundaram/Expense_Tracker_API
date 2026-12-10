
from database import engine, Base, get_db
from sqlalchemy.orm import Session
from sqlalchemy import Column, String, Integer, Float
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import func


class expense(Base):
    __tablename__ = "expensetracker"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    amount = Column(Float)
    category = Column(String)
    description = Column(String)


Base.metadata.create_all(bind=engine)


class table(BaseModel):
    title: str
    amount: float
    category: str
    description: str


app = FastAPI()


@app.post("/expensetracker", status_code=201)
def create_expense(table: table, db: Session = Depends(get_db)):
    new_expense = expense(**table.model_dump())
    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)
    return new_expense


@app.get("/expensetracker")
def getall_expense(db: Session = Depends(get_db)):
    return db.query(expense).all()

@app.get("/expensetracker/total")
def tot_amount(db: Session = Depends(get_db)):
    total = db.query(func.sum(expense.amount)).scalar()
    return {"total_expense": total or 0}


@app.get("/expensetracker/{expense_id}")
def get_expensedetail(expense_id: int, db: Session = Depends(get_db)):
    e_id = db.query(expense).filter(expense.id == expense_id).first()
    if e_id is None:
        raise HTTPException(status_code=404, detail="id not found")
    else:
        return e_id


class exp_update(BaseModel):
    title: str
    amount: float
    category: str
    description: str


@app.put("/expensetracker/{expense_id}")
def get_expensedetail(expense_id: int, up_table: exp_update, db: Session = Depends(get_db)):
    e_id = db.query(expense).filter(expense.id == expense_id).first()
    if e_id is None:
        raise HTTPException(status_code=404, detail="Task not found")
    e_id.title = up_table.title
    e_id.amount = up_table.amount
    e_id.category = up_table.category
    e_id.description = up_table.description
    db.commit()
    db.refresh(e_id)
    return e_id


@app.delete("/expensetracker/{expense_id}")
def delete_exp(exp_id: int, db: Session = Depends(get_db)):
    task = db.query(expense).filter(expense.id == exp_id).first()
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(task)
    db.commit()
    return {"message": "Task deleted successfully"}

