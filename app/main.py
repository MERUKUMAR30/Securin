from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import models
from app.schemas import RecipeCreate
from app.crud import create_recipe

app = FastAPI()


#DB Session Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


#1) GET ALL RECIPES WITH PAGINATION
@app.get("/api/recipes")
def get_recipes(page: int = 1, limit: int = 10, db: Session = Depends(get_db)):
    skip = (page - 1) * limit
    recipes = (
        db.query(models.Recipe)
        .order_by(models.Recipe.rating.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )
    total = db.query(models.Recipe).count()

    return {
        "page": page,
        "limit": limit,
        "total": total,
        "data": recipes
    }


#2) search recipes by title, cuisine, total_time, rating
@app.get("/api/recipes/search")
def search_recipes(
    title: str | None = None,
    cuisine: str | None = None,
    total_time: int | None = None,
    rating: float | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.Recipe)

    if title:
        query = query.filter(models.Recipe.title.ilike(f"%{title}%"))

    if cuisine:
        query = query.filter(models.Recipe.cuisine == cuisine)

    if total_time:
        query = query.filter(models.Recipe.total_time <= total_time)

    if rating:
        query = query.filter(models.Recipe.rating >= rating)

    results = query.order_by(models.Recipe.rating.desc()).all()

    return {
        "count": len(results),
        "data": results
    }


