from fastapi import FastAPI
from Services import routes, auth
from Config.database import Base, engine

# Crear las tablas
Base.metadata.create_all(bind=engine)


app = FastAPI()

app.include_router(routes.router)
app.include_router(auth.router)

# Ruta raíz
@app.get("/")
def read_root():
	return {"message": "Bienvenido a la API FastAPI"}
