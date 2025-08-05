from bson import ObjectId
from app.database import employee_collection
from app.schemas import EmployeeCreate, EmployeeUpdate

async def create_employee(data: EmployeeCreate):
    employee = data.dict()
    result = await employee_collection.insert_one(employee)
    employee["_id"] = str(result.inserted_id)
    return employee

async def get_all_employees():
    employees = []
    async for emp in employee_collection.find():
        emp["_id"] = str(emp["_id"])
        employees.append(emp)
    return employees

async def get_employee(emp_id: str):
    emp = await employee_collection.find_one({"_id": ObjectId(emp_id)})
    if emp:
        emp["_id"] = str(emp["_id"])
    return emp

async def update_employee(emp_id: str, data: EmployeeUpdate):
    updated = await employee_collection.update_one(
        {"_id": ObjectId(emp_id)},
        {"$set": data.dict()}
    )
    if updated.modified_count == 1:
        return await get_employee(emp_id)
    return None

async def delete_employee(emp_id: str):
    result = await employee_collection.delete_one({"_id": ObjectId(emp_id)})
    return result.deleted_count == 1
