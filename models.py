from sqlalchemy import Column, String, Float, DateTime
from sqlalchemy.orm import DeclarativeBase, sessionmaker

class Base(DeclarativeBase):
    pass


class EvaluationsHistory(Base):
    __tablename__ = 'evaluations_history'
    application_id = Column(String, primary_key=True)
    customer_id = Column(String, index=True)
    dept_to_income_ratio = Column(Float)
    status = Column(String)
    timestamp = Column(DateTime)

