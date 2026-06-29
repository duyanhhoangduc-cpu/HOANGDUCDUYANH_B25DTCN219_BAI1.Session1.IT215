from fastapi import FastAPI

app = FastAPI()

students = ["An", "Binh", "Cuong"]

@app.get("/getStudents")
def get_students():
    return {
        "message": "Danh sach sinh vien",
        "students": students
    }