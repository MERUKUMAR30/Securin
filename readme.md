# Recipe Data Collection & API Development

This project reads a large recipe JSON file, stores the data in PostgreSQL, and exposes REST API endpoints using FastAPI.  
The API supports pagination, sorting by rating, searching, and basic CRUD operations.

## Tech Stack
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- Uvicorn


##  Project Structure
US-RECIPE/
APP/
 crud.py
 database.py
 main.py
 models.py
 schemas.py
 utils.py
DATA/
 recipes.json
create_table.py
import_data.py 

##  Database Fields
- cuisine  
- title  
- rating  
- prep_time  
- cook_time  
- total_time  
- description  
- nutrients (JSONB)  
- serves  

Handles missing/NaN values by storing them as NULL.
