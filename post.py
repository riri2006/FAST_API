from fastapi import FastAPI

app = FastAPI()

@app.post("/student")
def create_student():
    return {
        "message": "Student created successfully",
        "name": "Riddhi",
        "age": 21
    }
