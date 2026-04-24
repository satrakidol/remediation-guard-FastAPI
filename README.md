Remediation GuardRemediation Guard is a FastAPI-based microservice designed to automate credit risk assessment. It evaluates loan requests by calculating the Debt-to-Income (DTI) ratio and persists the evaluation history for auditing and remediation purposes.

**Features:**
Automated Credit Scoring: Instantly classifies loan requests as Approved or Risky based on financial data.
Data Integrity: Uses Pydantic and Decimal types to ensure high-precision financial calculations (no floating-point errors).
Audit Trail: Every evaluation is assigned a unique UUID and stored in a database with a timestamp.
Auto-Documentation: Powered by FastAPI, offering instant Swagger UI and ReDoc endpoints.

**Tech Stack:**
Framework: FastAPI
Validation: Pydantic
Database: SQLAlchemy (ORM)
Language: 3.11.3

**API Endpoints**
1. Evaluate Credit
POST /evaluate-creditSubmits a new loan request for evaluation.
Request Body:JSON{
  "customer_id": "CUST-12345",
  "monthly_income": 5000.00,
  "monthly_debt_payments": 1200.00
}
Logic:The system calculates the DTI ratio: DTI = \frac{\text{Monthly Debt Payments}}{\text{Monthly Income}}
Status: Approved if $DTI \leq 0.45
Status: Risky if $DTI > 0.45$2. 

2. Evaluations History
GET /evaluations-history
Retrieves a complete list of all previous credit evaluations stored in the database. 

 **Installation & Setup**
Clone the repository:Bash: git clone https://github.com/satrakidol/remediation-guard.git
cd remediation-guard
Install dependencies:
 Bash: pip install fastapi uvicorn sqlalchemy pydantic
Run the application:
 Bash: uvicorn main:app --reload
Access the Docs:
 Swagger UI: http://127.0.0.1:8000/docs
 ReDoc: http://127.0.0.1:8000/redoc
 
**Project Structure**
main.py: The FastAPI application and endpoint logic.
models.py: SQLAlchemy database models.
database.py: Database configuration and session management.