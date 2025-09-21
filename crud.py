from sqlalchemy.orm import Session
from . import modelo, schema

def get_users(db: Session):
    return db.query(modelo.Usuario).all()

def create_user(db: Session, user: schema.UserCreate):
    db_user = modelo.Usuario(name=user.name, email=user.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
