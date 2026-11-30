from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


db_url = "postgresql://postgres:Jeevan%402004@localhost:9110/fastapi"
engine = create_engine(db_url)

session = sessionmaker(autocommit = False, autoflush= False, bind = engine)

# postgresql://username:password@host:port/database_name