from contextlib import asynccontextmanager
from datetime import date

import psycopg
from fastapi import FastAPI, HTTPException, Response
from psycopg.types.json import Jsonb

from app.db import check_database, get_conn
from app.estimator import estimate_meal
from app.schemas import MealCreate, UserCreate
from app.targets import protein_target


@asynccontextmanager
async def lifespan(app):
    check_database()  # raises an error if the database can't be reached
    print("Database: connected")
    yield


app = FastAPI(title="meals-api", lifespan=lifespan)


@app.get("/healthz")
def healthz(response: Response):
    try:
        check_database()
    except psycopg.Error:
        response.status_code = 503
        return {"status": "degraded", "database": "unreachable"}
    return {"status": "ok", "database": "ok"}


@app.post("/api/users", status_code=201)
def create_user(body: UserCreate):
    target = body.protein_target_g
    if target is None:
        target = protein_target(body.weight_kg)
    with get_conn() as conn:
        user = conn.execute(
            "INSERT INTO users (name, age, weight_kg, height_cm, protein_target_g) "
            "VALUES (%s, %s, %s, %s, %s) RETURNING *",
            (body.name, body.age, body.weight_kg, body.height_cm, target),
        ).fetchone()
    return user


@app.get("/api/users")
def list_users():
    with get_conn() as conn:
        return conn.execute("SELECT * FROM users ORDER BY id").fetchall()


@app.get("/api/users/{user_id}")
def get_user(user_id: int):
    with get_conn() as conn:
        user = conn.execute("SELECT * FROM users WHERE id = %s", (user_id,)).fetchone()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.post("/api/users/{user_id}/meals", status_code=201)
def create_meal(user_id: int, body: MealCreate):
    with get_conn() as conn:
        user = conn.execute(
            "SELECT id, protein_target_g FROM users WHERE id = %s", (user_id,)
        ).fetchone()
        if user is None:
            raise HTTPException(status_code=404, detail="User not found")

        estimate = estimate_meal(body.text)
        today = date.today()

        meal = conn.execute(
            "INSERT INTO meals (user_id, eaten_on, text, items, protein_g) "
            "VALUES (%s, %s, %s, %s, %s) RETURNING id",
            (
                user_id,
                today,
                body.text,
                Jsonb(estimate["items"]),
                estimate["protein_g"],
            ),
        ).fetchone()

        return {"meal_id": meal["id"]}  # temporary
