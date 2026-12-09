from fastapi import FastAPI

app=FastAPI()
@app.get("/")
def hello():
    return{"message": "Hello there!"}

@app.get("/greet")
def greet():
    return{"message":"good evening ladies and gentleman"}