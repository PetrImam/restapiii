from models import Advertisement


def create_ad(db, ad):
    obj = Advertisement(**ad.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def get_ad(db, ad_id: int):
    return db.query(Advertisement).filter(Advertisement.id == ad_id).first()


def delete_ad(db, obj):
    db.delete(obj)
    db.commit()


def search_ads(db, title=None, author=None, limit=10, offset=0):
    q = db.query(Advertisement)
    if title:
        q = q.filter(Advertisement.title.ilike(f"%{title}%"))
    if author:
        q = q.filter(Advertisement.author.ilike(f"%{author}%"))
    return q.offset(offset).limit(limit).all()
