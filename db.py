import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="studentdb",
    user="postgres",
    password="your_password"
    )

cur = conn.cursor()
        