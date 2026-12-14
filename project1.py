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

@app.get("/view/{cafe_id}")
def ViewCafe(cafe_id=str):
    data=load_data()
    if cafe_id in data:
        return data[cafe_id]
    else:
        return{"error":"Cafe not found"}