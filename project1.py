from fastapi import FastAPI
import json

app=FastAPI()

def load_data():
    with open("cafe.json","r") as f:
        return json.load(f)
@app.get("/")
def Home():
    return{"message":"home page"}
@app.get("/about")
def Get():
    return{"message":"Hii this is cafe management system"}

@app.get("/view")
def View():
    data=load_data()
    return data