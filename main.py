from pydantic import BaseModel, Field  # pydantic converts the incoming JSON (which is just text) into Python objects (like Decimal) automatically.
from decimal import Decimal
from fastapi import FastAPI, Query, Depends
import uuid
import datetime
from database import init_db, Session, get_db
from models import EvaluationsHistory

app = FastAPI(title="Remediation Guard")

init_db()


class LoanRequest(BaseModel):
    customer_id: str
    monthly_income: Decimal = Field(gt=0, description='Monthly income should be higher than 0')
    monthly_debt_payments: Decimal = Field(ge=0, description='Debt cannot be negative')


@app.post('/evaluate-credit')
def evaluate_credit(request: LoanRequest, db: Session = Depends(get_db)):
    dept_to_income_ratio = request.monthly_debt_payments / request.monthly_income
    application_id = str(uuid.uuid4())  # random numeric

    if dept_to_income_ratio > 0.45:
        status = 'Risky'
    else:
        status = 'Approved'

    db_entry = EvaluationsHistory(
        application_id=application_id,
        customer_id=request.customer_id,
        dept_to_income_ratio=round(dept_to_income_ratio, 3),
        status=status,
        timestamp=datetime.datetime.now()
        )

    db.add(db_entry)
    db.commit()
    db.refresh(db_entry)
    return db_entry


@app.get('/evaluations-history')
def get_evaluations_history(db: Session = Depends(get_db)):
    evaluations_history = db.query(EvaluationsHistory).all()
    return {'evaluations_history': evaluations_history}


@app.get('/search-evaluations-by-customer_id')
def get_evaluations_history_by_customer_id(
    customer_id: str = Query(
        min_length=3,
        max_length=20,
        description="The unique ID for the bank customer"
    ),
    db: Session = Depends(get_db)
):

    results = db.query(EvaluationsHistory).filter(EvaluationsHistory.customer_id == customer_id).all()

    if not results:
        return {'message': f'No records found for customer:{customer_id}'}

    return {'count ': len(results), ' customer: ': customer_id, 'Evaluations: ': results}
