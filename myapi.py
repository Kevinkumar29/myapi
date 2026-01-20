from fastapi import FastAPI, Path
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

students = {
    1: {
        "name" : "kevin",
        "std" : "12th",
        "age" : 17,
    }
}

class Student (BaseModel):
    name : str
    std : str
    age : int


class UpdateStudent (BaseModel): 
    name : Optional[str] = None
    std : Optional[str] = None
    age : Optional[int] = None

@app.get("/")
def index():
    return {"name": "first kev"}


@app.get("/get.student_data/{student_id}")
def get_student_data(student_id: int = Path(..., description= "Student to be viewed")):
    return students[student_id]

@app.get("/get_student_data/{student_name}")
def get_student_data(*, student_name: Optional[str] = None, test : int):
    for student_id in students:
        if students[student_id]["name"] == student_name:
            return students[student_id]
        
    return {
        "Data" : "Not Found"
    }

@app.post("/create_student/{student_id}")
def create_student(student_id : int, student : Student):
    if student_id in students:
        return {
            "Data" : "Student id already registered"
        }  

    students[student_id] = student

    return students[student_id]        


@app.put("/update_student/{student_id}")
def update_student(student_id : int, student : UpdateStudent):
    if student_id not in students:
        return {
            "Error" : "Student not found"
        }
    
    if student.name != None:
        students[student_id].name = student.name
    
    if student.std != None:
        students[student_id].std = student.std

    if student.age != None:
        students[student_id].age = student.age
    

    return students[student_id]


@app.delete("/delete_student/{student_id}")
def delete_student(student_id : int):
    if student_id not in students :
        return {"Error" : "Student not found"}
    
    del students[student_id]

    return {"Message" : "Data deleted successfully"}


