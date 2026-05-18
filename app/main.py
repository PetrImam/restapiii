from fastapi import FastAPI, Depends, HTTPException, Response
from sqlalchemy.orm import Session
import models, schemas, crud
from database import engine, Base, get_db

app = FastAPI(title="REST API 1 - 5+ version")

Base.metadata.create_all(bind=engine)


@app.post("/advertisement", response_model=schemas.AdResponse, status_code=201)
def create(ad: schemas.AdCreate, db: Session = Depends(get_db)):
    return crud.create_ad(db, ad)


@app.get("/advertisement/{ad_id}", response_model=schemas.AdResponse)
def get(ad_id: int, db: Session = Depends(get_db)):
    obj = crud.get_ad(db, ad_id)
    if not obj:
        raise HTTPException(404, "Advertisement not found")
    return obj


@app.patch("/advertisement/{ad_id}", response_model=schemas.AdResponse)
def update(ad_id: int, data: schemas.AdUpdate, db: Session = Depends(get_db)):
    obj = crud.get_ad(db, ad_id)
    if not obj:
        raise HTTPException(404, "Advertisement not found")
    for k, v in data.dict(exclude_unset=True).items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj


@app.delete("/advertisement/{ad_id}", status_code=204)
def delete(ad_id: int, db: Session = Depends(get_db)):
    obj = crud.get_ad(db, ad_id)
    if not obj:
        raise HTTPException(404, "Advertisement not found")
    crud.delete_ad(db, obj)
    return Response(status_code=204)


@app.get("/advertisement", response_model=list[schemas.AdResponse])
def search(
    title: str = None,
    author: str = None,
    limit: int = 10,
    offset: int = 0,
    db: Session = Depends(get_db),
):
    return crud.search_ads(db, title, author, limit, offset)
