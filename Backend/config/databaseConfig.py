from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

data_base_url = "postgresql+psycopg://admin:secret@localhost:5432/fastapi"
data_base_engine = create_engine(data_base_url)
data_base_session = sessionmaker(bind=data_base_engine,autoflush=False,autocommit=False)