from flask import Flask
import psycopg2
import os
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

POSTGRES_USER = os.getenv("POSTGRES_USER")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")
POSTGRES_DB = os.getenv("POSTGRES_DB")

app = Flask(__name__)

@app.route("/")
def hello():
    conn = psycopg2.connect(connection_string)
    cursor = conn.cursor()
    cursor.execute("SELECT count FROM visits;")
    counter = cursor.fetchone()[0]
    cursor.execute(f"UPDATE visits SET count = {counter + 1};")
    conn.commit()
    cursor.close()
    conn.close()
    return f'Count- {counter}'


@app.route("/health")
def check_status():
    conn = psycopg2.connect(connection_string)
    if conn.status == 1:
        conn.close()
        return f"Status - 200"
    return f"Status - 500"




connection_string = f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@postgres_container:5432/{POSTGRES_DB}"
conn = psycopg2.connect(connection_string)
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS visits (count integer DEFAULT 0 PRIMARY KEY);")
cursor.execute("INSERT INTO visits (count) SELECT 0 WHERE NOT EXISTS (SELECT 1 FROM visits);")
conn.commit()
cursor.close()
conn.close()

if __name__ == "__main__":
    app.run(port=8080, host='0.0.0.0')
