from fastapi import FastAPI, Path

app = FastAPI()

students = {
    1: {
        "name" : "kevin",
        "std" : "12th",
        "age" : 17,
    }
}

@app.get("/")
def index():
    return {"name": "first kev"}


@app.get("/get.student_data/{student_id}")
def get_student_data(student_id: int = Path(None, description= "Student to be viewed")):
    return students[student_id]

@app.get("/get.student_data/{student_name}")
def get_student_data(student_name: str = None):
    for student_id in students:
        if students[student_id]["name"] == student_name:
            return students[student_id]
        
    return {
        "Data" : "Not Found"
    }
