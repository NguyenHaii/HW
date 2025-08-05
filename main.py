from fastapi import FastAPI, HTTPException
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import crud
from app.schemas import EmployeeCreate, EmployeeUpdate, EmployeeOut
import uvicorn


app = FastAPI()

@app.post("/employees/", response_model=EmployeeOut)
async def create(emp: EmployeeCreate):
    return await crud.create_employee(emp)

@app.get("/employees/", response_model=list[EmployeeOut])
async def get_all():
    return await crud.get_all_employees()

@app.get("/employees/{emp_id}", response_model=EmployeeOut)
async def get_one(emp_id: str):
    emp = await crud.get_employee(emp_id)
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    return emp

@app.put("/employees/{emp_id}", response_model=EmployeeOut)
async def update(emp_id: str, emp: EmployeeUpdate):
    updated = await crud.update_employee(emp_id, emp)
    if not updated:
        raise HTTPException(status_code=404, detail="Employee not found")
    return updated

@app.delete("/employees/{emp_id}")
async def delete(emp_id: str):
    deleted = await crud.delete_employee(emp_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Employee not found")
    return {"message": "Deleted"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

