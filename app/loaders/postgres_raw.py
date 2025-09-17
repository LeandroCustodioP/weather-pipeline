import os, sys, json, psycopg2
def load_from_stdin():
    payload = json.load(sys.stdin)
    dsn = os.getenv("PG_DSN")
    if not dsn:
        raise RuntimeError("Defina PG_DSN no ambiente")
    with psycopg2.connect(dsn) as conn, conn.cursor() as cur:
        cur.execute("""
            INSERT INTO raw.weather_hourly_json (source, payload)
            VALUES (%s, %s::jsonb)
            RETURNING id;
        """, (payload["source"], json.dumps(payload["payload"])))
        print(cur.fetchone()[0])


if __name__ == "__main__":
    load_from_stdin()
    