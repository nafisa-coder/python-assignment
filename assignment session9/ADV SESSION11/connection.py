"""
postgresql://neondb_owner:npg_KUOZ0ytDErG1@ep-quiet-boat-bii9svjn-pooler.c-5.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require

"""


import psycopg2

# Connect to PostgreSQL
conn = psycopg2.connect(
    host="ep-quiet-boat-bii9svjn-pooler.c-5.ap-southeast-1.aws.neon.tech",
    user="neondb_owner",
    password="npg_KUOZ0ytDErG1",
    dbname="postgres",
    sslmode="require"
)

conn.autocommit = True
cur = conn.cursor()

# Check database
cur.execute(
    "SELECT 1 FROM pg_database WHERE datname = %s",
    ("tuition_fee_db",)
)

if cur.fetchone() is None:
    cur.execute("CREATE DATABASE tuition_fee_db")

cur.close()
conn.close()


# Connect to tuition_fee_db

"""
postgresql://neondb_owner:npg_KUOZ0ytDErG1@ep-quiet-boat-bii9svjn-pooler.c-5.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require
"""
conn = psycopg2.connect(
    host="ep-quiet-boat-bii9svjn-pooler.c-5.ap-southeast-1.aws.neon.tech",
    user="neondb_owner",
    password="npg_KUOZ0ytDErG1",
    dbname="tuition_fee_db",
    sslmode="require"


)

cur = conn.cursor()

# Create table
query = """
CREATE TABLE IF NOT EXISTS students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    class_name VARCHAR(50),
    monthly_fee INTEGER
)
"""

cur.execute(query)
conn.commit()

print("Table ready")