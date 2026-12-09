from app.core.database import Base, engine
from app.models import User


def create_tables():

    print("Registered tables:", Base.metadata.tables.keys())
    Base.metadata.create_all(bind=engine)