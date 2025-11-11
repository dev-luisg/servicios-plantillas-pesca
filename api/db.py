
import os
from sqlmodel import create_engine,Session
from urllib.parse import quote_plus
from dotenv import load_dotenv
load_dotenv()
#engine=create_engine("postgresql://username:password@ip:port/dbname", echo=True, connect_args=connect_args)

password=os.getenv("DATABASE_PASSWORD")
user=os.getenv("DATABASE_USER")
host=os.getenv("DATABASE_HOST")
port=os.getenv("DATABASE_PORT")

pass_encoded = quote_plus(password)
engine = create_engine(f"postgresql://{user}:{pass_encoded}@{host}:{port}/sedener_gasolina")
#engine = create_engine(f"postgresql://postgres:admin@localhost:5432/sedener_gasolina")
def get_session():
    with Session(engine) as session:
        yield session