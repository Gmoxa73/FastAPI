from sqlalchemy.orm import Session
import models, schemas

def create_advertisement(db: Session, ad_in: schemas.AdvertisementCreate):
    ad = models.Advertisement(
        title=ad_in.title,
        description=ad_in.description,
        price=ad_in.price,
        author=ad_in.author
    )
    db.add(ad)
    db.commit()
    db.refresh(ad)
    return ad

def get_advertisement(db: Session, advertisement_id: int):
    return db.query(models.Advertisement).filter(models.Advertisement.id == advertisement_id).first()

def update_advertisement(db: Session, advertisement_id: int, ad_in: dict):
    ad = db.query(models.Advertisement).filter(models.Advertisement.id == advertisement_id).first()
    if not ad:
        return None
    for k, v in ad_in.items():
        setattr(ad, k, v)
    db.commit()
    db.refresh(ad)
    return ad

def delete_advertisement(db: Session, advertisement_id: int):
    ad = db.query(models.Advertisement).filter(models.Advertisement.id == advertisement_id).first()
    if not ad:
        return None
    db.delete(ad)
    db.commit()
    return ad

def search_advertisements(db: Session, **query_params):
    q = db.query(models.Advertisement)
    if "title" in query_params and query_params["title"]:
        q = q.filter(models.Advertisement.title.contains(query_params["title"]))
    if "author" in query_params and query_params["author"]:
        q = q.filter(models.Advertisement.author.contains(query_params["author"]))
    if "min_price" in query_params and query_params["min_price"] is not None:
        q = q.filter(models.Advertisement.price >= query_params["min_price"])
    if "max_price" in query_params and query_params["max_price"] is not None:
        q = q.filter(models.Advertisement.price <= query_params["max_price"])
    if "created_after" in query_params and query_params["created_after"]:
        q = q.filter(models.Advertisement.created_at >= query_params["created_after"])
    return q.all()