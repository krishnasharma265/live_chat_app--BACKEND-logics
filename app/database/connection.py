from app.models import user,message
from app.database.database import sessionlocal,engine

def db_init():
    user.Base.metadata.create_all(bind=engine)

def get_db():
    db=sessionlocal()
    try:
        yield db
    finally:
        db.close()