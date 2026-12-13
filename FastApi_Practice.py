from fastapi import FastAPI, Request, Path
# from fastapi.responses import HTMLResponse
# from fastapi.templating import Jinja2Templates
# from pathlib import Path
# from pathlib import Path
from pydantic import BaseModel
from typing import Optional

students = {
    1:{
        "name": "Ali",
        "Phone": 123456,
        "address": "Parachinar"
    },
    2: {
        "name": "Hassan",
        "Phone": 123456827227,
        "address": "Nastikat"
    }
}

class Student(BaseModel):
    name: str
    phone: int
    address : str

class Update_Student(BaseModel):
    name: Optional[str] = None
    phone: Optional[int] = None
    address: Optional[str] = None


# BASE_DIR = Path(__file__).resolve().parent
# templates = Jinja2Templates(directory=BASE_DIR / "templates")
app = FastAPI(title='Web_Application')
@app.get("/") # response_class=HTMLResponse
def home(): # request: Request
    return {"name": "92929291092"} # templates.TemplateResponse(request=request, name="index.html")

@app.get("/get-student/{student_id}")
def get_student(student_id: int = Path(description="The Id of the student you want to view", gt=0, lt=6)):
    return students[student_id]

@app.get("/get-by-name")
def get_student(name: Optional[str] = None):
    for student_id in students:
        if students[student_id]["name"] == name:
            return students[student_id]
    return {"Data": "Student not found"}

@app.post("/create_student/{student_id}")
def create_student(student_id : int, student: Student):
    if student_id in students:
        return {"Error": " Student Exists"}
    students[student_id] = student
    return students[student_id]

@app.put("/update-student/{student_id}")
def update_student(student_id : int, student: Update_Student):
    if student_id not in students:
        return {"Error": "Student does not exist"}
    if student.name != None:
        students[student_id]["name"] = student.name
    if student.phone != None:
        students[student_id]["phone"] = student.phone
    if student.address != None:
        students[student_id]["address"] = student.address

    
    return students[student_id]

@app.delete("/delete-student/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        return {"Error": "student does not exist"}
    del students[student_id]
    return {"Message": "Student deleted successfully"}
