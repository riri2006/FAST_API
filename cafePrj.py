from fastapi import FastAPI, HTTPException, Path, Query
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
def ViewCafe(cafe_id:str=Path(
    ..., 
    description='ID of cafes stored in DB',
    example='C001'
)):
    data=load_data()
    if cafe_id in data:
        return data[cafe_id]

    raise HTTPException(status_code=404, detail="WRONG CAFE ID")

