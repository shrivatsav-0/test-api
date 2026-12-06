from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="AWS EC2 FastAPI Demo",
    description="Employee Management API deployed on AWS EC2",
    version="1.0.0"
)

# Sample employee data
employees = [
    {"id": 1, "name": "Rahul", "role": "Python Developer"},
    {"id": 2, "name": "Priya", "role": "Data Analyst"}
]

class Employee(BaseModel):
    name: str
    role: str

@app.get("/")
def home():
    return {
        "message": "FastAPI is running on AWS EC2!",
        "application": "Employee Management API",
        "status": "success"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/employees")
def get_employees():
    return employees

@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )

@app.post("/employees", status_code=201)
def create_employee(employee: Employee):
    new_employee = {
        "id": max(
            [e["id"] for e in employees],
            default=0
        ) + 1,
        "name": employee.name,
        "role": employee.role
    }

    employees.append(new_employee)

    return new_employee
