import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse

userlist = [{"name": "AAA"}, {"name": "Bee"}, {"name": "Cat"}]


class Handler(BaseHTTPRequestHandler):

    def do_POST(self):
        path = urlparse(self.path).path
        if path == "/users":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(b"POST users ok\n")
        else:
            self.send_response(404)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(b"Not Found\n")

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/users":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()

            response = json.dumps(userlist)
            self.wfile.write(response.encode("utf-8"))
        else:
            self.send_response(404)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(b"Not Found\n")


server = HTTPServer(("", 3000), Handler)
print("Server running at http://localhost:3000/")
server.serve_forever()
