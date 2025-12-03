# from sqlalchemy import select
# from my_project.domain.models import Review

# def create_review(db, review_schema):
#     review_data = review_schema.model_dump()
#     db_review = Review(**review_data)
    
#     db.add(db_review)
#     db.commit()
#     db.refresh(db_review)
#     return db_review

# def get_review(db, film_id, user_id):
#     query = select(Review).where(Review.film_id == film_id,Review.user_id == user_id)
    
#     return db.scalars(query).first()

# def update_review(db, db_review, review_update):
#     update_data = review_update.model_dump(exclude_unset=True)
    
#     for key, value in update_data.items():
#         setattr(db_review, key, value)
        
#     db.commit()
#     db.refresh(db_review)
#     return db_review

# def delete_review(db, db_review):
#     db.delete(db_review)
#     db.commit()


# def get_reviews_for_film(db, film_id, skip = 0, limit = 100):
#     query = select(Review).where(Review.film_id == film_id).offset(skip).limit(limit)
    
#     return db.scalars(query).all()

# def get_reviews_by_user(db, user_id, skip = 0, limit = 100):
#     query = select(Review).where(Review.user_id == user_id ).offset(skip).limit(limit)
        
#     return db.scalars(query).all()

from sqlalchemy import select
from sqlalchemy.orm import selectinload  # 👈 Додано
from my_project.domain.models import Review, Film, User  # 👈 Додано Film та User

def create_review(db, review_schema):
    review_data = review_schema.model_dump()
    db_review = Review(**review_data)
    
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review

def get_review(db, film_id, user_id):
    query = select(Review).where(Review.film_id == film_id,Review.user_id == user_id)
    
    return db.scalars(query).first()

def update_review(db, db_review, review_update):
    update_data = review_update.model_dump(exclude_unset=True)
    
    for key, value in update_data.items():
        setattr(db_review, key, value)
        
    db.commit()
    db.refresh(db_review)
    return db_review

def delete_review(db, db_review):
    db.delete(db_review)
    db.commit()


def get_reviews_for_film(db, film_id, skip = 0, limit = 100):
    query = select(Review).where(Review.film_id == film_id).offset(skip).limit(limit)
    
    return db.scalars(query).all()

def get_reviews_by_user(db, user_id, skip = 0, limit = 100):
    query = select(Review).where(Review.user_id == user_id ).offset(skip).limit(limit)
        
    return db.scalars(query).all()


def get_films_with_reviews(db, skip: int = 0, limit: int = 10):

    
    query = (
        select(Film)
        .options(
            selectinload(Film.reviews)
            .selectinload(Review.user) 
        )
        .order_by(Film.id)
        .offset(skip)
        .limit(limit)
    )
    
    return db.scalars(query).all()

