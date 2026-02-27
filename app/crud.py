from sqlalchemy.orm import Session
from app.models import Recipe
from app.schemas import RecipeCreate

def create_recipe(db: Session, recipe: RecipeCreate):
    db_recipe = Recipe(
        cuisine=recipe.cuisine,
        title=recipe.title,
        rating=recipe.rating,
        prep_time=recipe.prep_time,
        cook_time=recipe.cook_time,
        total_time=recipe.total_time,
        description=recipe.description,
        nutrients=recipe.nutrients,
        serves=recipe.serves
    )
    db.add(db_recipe)
    db.commit()
    db.refresh(db_recipe)
    return db_recipe