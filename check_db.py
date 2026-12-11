from dotenv import load_dotenv
import os
from sqlalchemy import create_engine, text

load_dotenv(".env", override=True)
engine = create_engine(os.getenv("DATABASE_URL"))

tables = ["user", "product", "auction", "bid", "payment", "winner", "app_setting"]

with engine.connect() as conn:
    print("DATABASE RECORD COUNTS:")
    for table in tables:
        count = conn.execute(
            text(f'SELECT COUNT(*) FROM "{table}"')
        ).scalar()
        print(f"{table}: {count}")

engine.dispose()
