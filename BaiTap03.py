from fastapi import FastAPI

app = FastAPI()
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]
@app.get("/students/active")
def get_student_active():
    active_student = []
    for i in students:
        if i["status"] == "active":
            active_student.append(i)
    if len(active_student) == 0:
        return{
        "message": "Không có sinh viên đang học",
        "data": active_student
        }

    return active_student
