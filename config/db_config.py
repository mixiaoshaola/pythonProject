from sqlalchemy import create_engine

class DBConfig:
    engine = create_engine(
        "postgresql+psycopg://postgres:123456@localhost:5432/warehouse"
    )