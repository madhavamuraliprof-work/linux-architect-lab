from http.server import HTTPServer, BaseHTTPRequestHandler
import json, os

class ArchitectHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        response = {
            "status": "LIVE",
            "architect": "Madhava",
            "stack": "Python + PostgreSQL + Docker + Trivy + Nginx HTTPS",
            "db_host": os.getenv("DB_HOST", "localhost")
        }
        self.wfile.write(json.dumps(response).encode())

print("🚀 Flagship API running on port 8000...")
HTTPServer(("0.0.0.0", 8000), ArchitectHandler).serve_forever()
