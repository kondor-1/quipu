import psycopg
import os
from dotenv import load_dotenv

load_dotenv()

with psycopg.connect(
    host=os.getenv("POSTGRES_HOST"),
    port=int(os.getenv("POSTGRES_HOST_PORT")),
    dbname=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD")
) as conn:
    with conn.cursor as cur:
        cur.execute("SELECT version();")
        result = cur.fetchone()
        print(result)