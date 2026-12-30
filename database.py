from sqlalchemy import create_engine

from sqlalchemy.orm import sessionmaker, declarative_base


DATABASE_URL="postgresql+psycopg2://student_database_6un3_user:ZxLklyod6k0FEZFjvOYwHqhNOIH3UHau@dpg-dcq9ma3rjlhs73fl0ba0-a.oregon-postgres.render.com/student_database_6un3"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()