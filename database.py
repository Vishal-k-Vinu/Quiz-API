from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base


URL_DATABASE = 'postgresql://postgres:root@localhost:5433/Quiz'

engine = create_engine (URL_DATABASE)

sessionlocal = sessionmaker (autoflush=False,bind=engine)

Base = declarative_base()