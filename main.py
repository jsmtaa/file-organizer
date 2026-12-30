import os

import psycopg
from dotenv import load_dotenv

load_dotenv()

with psycopg.connect(
    dbname=os.environ["DB_NAME"],
    user=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
    host="localhost",
) as conn, conn.cursor() as cur:
    cur.execute("SELECT * FROM runs")
    print(cur.fetchall())
