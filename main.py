from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import modelo, schema, crud, crearConexion

modelo.Base.metadata.create_all(bind=crearConexion.engine)

app = FastAPI()



def get_db():
    db = crearConexion.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/users", response_model=list[schema.UserResponse])
def read_users(db: Session = Depends(get_db)):
    return crud.get_users(db)

@app.post("/users", response_model=schema.UserResponse)
def create_user(user: schema.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, user)
