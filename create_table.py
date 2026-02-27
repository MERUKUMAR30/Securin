from app.database import Base, engine
from app.models import Recipe
print("Creating tables...")
Base.metadata.create_all(bind=engine)