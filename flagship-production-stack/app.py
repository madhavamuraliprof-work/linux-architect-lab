from http.server import HTTPServer, BaseHTTPRequestHandler
import json, os, psycopg2

def record_visit():
    conn = psycopg2.connect(host=os.getenv("DB_HOST", "flagship-db"), database="flagship_db", user="architect", password="securepass")
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS visits (id SERIAL PRIMARY KEY, ts TIMESTAMP DEFAULT NOW());")
    cur.execute("INSERT INTO visits DEFAULT VALUES RETURNING id;")
    count = cur.fetchone()
    conn.commit(); cur.close(); conn.close()
    return count

class ArchitectHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        count = record_visit()
        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"status": "LIVE", "architect": "Madhava", "total_db_visits": count}).encode())

HTTPServer(("0.0.0.0", 8000), ArchitectHandler).serve_forever()
