from fastapi import FastAPI

app=FastAPI()
@app.get("/")
def Greet():
    return{"message": "Hello there!"}