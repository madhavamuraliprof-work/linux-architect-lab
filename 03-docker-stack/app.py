import os
import psycopg2
from http.server import BaseHTTPRequestHandler, HTTPServer

DB_PASS = os.environ.get("DB_PASSWORD")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        conn = psycopg2.connect(host="db", database="postgres", user="postgres", password=DB_PASS)
        cur = conn.cursor()
        cur.execute("CREATE TABLE IF NOT EXISTS visits (id SERIAL PRIMARY KEY);")
        cur.execute("INSERT INTO visits DEFAULT VALUES;")
        cur.execute("SELECT COUNT(*) FROM visits;")
        count = cur.fetchone()[0]
        conn.commit()
        cur.close()
        conn.close()

        self.send_response(200)
        self.end_headers()
        self.wfile.write(f"Madhava SRE Lab - Total Live Visits Stored in Postgres: {count}\n".encode())

HTTPServer(("0.0.0.0", 80), Handler).serve_forever()
