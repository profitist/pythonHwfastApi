from database.database import SessionLocal


def get_db():
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        db.close()
