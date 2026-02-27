from app.database import SessionLocal
from app.utils import load_recipes_json
from app.schemas import RecipeCreate
from app.crud import create_recipe
db = SessionLocal()
data = load_recipes_json("data/recipes.json")
for key, item in data.items():
    recipe = RecipeCreate(
        cuisine=item.get("cuisine"),
        title=item.get("title"),
        rating=item.get("rating"),
        prep_time=item.get("prep_time"),
        cook_time=item.get("cook_time"),
        total_time=item.get("total_time"),
        description=item.get("description"),
        nutrients=item.get("nutrients"),
        serves=item.get("serves")
    )
    create_recipe(db, recipe)
print("Data imported successfully.")