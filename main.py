from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from database import SessionLocal, init_db
import  models, schemas, crud

app = FastAPI(title="Advertisements API")

# Создаем и инициализируем БД при запуске
@app.on_event("startup")
def startup():
    init_db()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/advertisement", response_model=schemas.AdvertisementRead, status_code=201)
def create_advertisement(ad_in: schemas.AdvertisementCreate, db: Session = Depends(get_db)):
    ad = crud.create_advertisement(db, ad_in)
    return ad

@app.get("/advertisement/{advertisement_id}", response_model=schemas.AdvertisementRead)
def read_advertisement(advertisement_id: int, db: Session = Depends(get_db)):
    ad = crud.get_advertisement(db, advertisement_id)
    if not ad:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    return ad

@app.patch("/advertisement/{advertisement_id}", response_model=schemas.AdvertisementRead)
def update_advertisement(advertisement_id: int, ad_in: dict, db: Session = Depends(get_db)):
    # ad_in может содержать поля: title, description, price, author
    allowed_fields = {"title", "description", "price", "author"}
    update_data = {k: v for k, v in ad_in.items() if k in allowed_fields}
    if not update_data:
        raise HTTPException(status_code=400, detail="No valid fields to update")
    ad = crud.update_advertisement(db, advertisement_id, update_data)
    if not ad:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    return ad

@app.delete("/advertisement/{advertisement_id}", response_model=schemas.AdvertisementRead)
def delete_advertisement(advertisement_id: int, db: Session = Depends(get_db)):
    ad = crud.delete_advertisement(db, advertisement_id)
    if not ad:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    return ad

@app.get("/advertisement", response_model=List[schemas.AdvertisementRead])
def search_advertisements(
    title: Optional[str] = None,
    author: Optional[str] = None,
    min_price: Optional[int] = None,
    max_price: Optional[int] = None,
    created_after: Optional[datetime] = None,
    db: Session = Depends(get_db)
):
    ads = crud.search_advertisements(
        db,
        title=title,
        author=author,
        min_price=min_price,
        max_price=max_price,
        created_after=created_after
    )
    return ads