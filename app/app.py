import os
import time

import psycopg2
from flask import Flask

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "changeme")


def get_conn():
    last_err = None
    for _ in range(15):
        try:
            return psycopg2.connect(
                host=os.environ.get("DB_HOST", "db"),
                dbname=os.environ["POSTGRES_DB"],
                user=os.environ["POSTGRES_USER"],
                password=os.environ["POSTGRES_PASSWORD"],
            )
        except psycopg2.OperationalError as err:
            last_err = err
            time.sleep(2)
    raise last_err


@app.route("/")
def index():
    conn = get_conn()
    with conn, conn.cursor() as cur:
        cur.execute("INSERT INTO visits (path) VALUES ('/')")
        cur.execute("SELECT count(*) FROM visits")
        total = cur.fetchone()[0]
    conn.close()
    return f"<h1>Harbor Notes</h1><p>Total visits: {total}</p>"


@app.route("/health")
def health():
    return {"status": "ok"}


@app.route("/boom")
def boom():
    return str(1 / 0)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
