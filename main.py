from typing import List

from fastapi import FastAPI
from pydantic import BaseModel
from starlette.responses import Response, JSONResponse

app = FastAPI()


@app.get("/ping")
def get_ping():
    return Response(content='pong', status_code=200, media_type='text/plain')

class Car(BaseModel):
    id: str
    brand: str
    model: str
    Characteristics: object

List_car: List[Car] = []
@app.post("/cars")
def post_cars(new_car: List[Car]):
    List_car.extend(new_car)

    database = []
    for car in List_car:
        car_json = {
            "id" : car.id,
            "brand" : car.brand,
            "model" : car.model,
            "Characteristics" : car.Characteristics
        }

        database.append(car_json)

    return JSONResponse(content=database, status_code=201)


@app.get("/cars")
def get_cars():
    database = []
    for car in List_car:
        car_json = {
            "id" : car.id,
            "brand" : car.brand,
            "model" : car.model,
            "Characteristics" : car.Characteristics
        }
        database.append(car_json)
    return JSONResponse(content=database, status_code=200)

@app.get("/cars/{id}")
def get_cars_byid(car: Car):
    for i, p in enumerate(List_car):
        if p.id == car.id:

            List_car[i] == car
            return JSONResponse(content=car.model_dump(), status_code=200)

    List_car.append(car)
    return JSONResponse(content=car.model_dump(), status_code=201)