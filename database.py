from sqlalchemy import create_engine

from sqlalchemy.orm import sessionmaker, declarative_base


DATABASE_URL="postgresql+psycopg2://student_database_2d0i_user:JXeVMILkdugfv8ugn14zK9qhIDrVuwl8@dpg-dcqcpf7b9u1s73cbtt40-a.oregon-postgres.render.com/student_database_2d0i"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()