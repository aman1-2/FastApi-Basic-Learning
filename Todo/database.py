import os # Import the OS Module
from dotenv import load_dotenv # Import the load_dotenv function from dotenv module.
from sqlalchemy import create_engine, MetaData
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

load_dotenv()
DATABASE_URL = os.getenv('DB_URL')

engine = create_engine(DATABASE_URL) # Create a SQLAlchemy Engine
# What is a sql alchemy engine ?
# An engine is a factory for connection object. It encapsulates a connection
# pool that minimizes the cost of connecting to the database by reusing
# exisitng connections and provides a consistent API for working with transactions.

metaData = MetaData() # Create a SQLAlchemy MetaData Object

# Create a SQLAlchemy sessionmaker object
Sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base() # Create s SQLAlchemy declarative base object