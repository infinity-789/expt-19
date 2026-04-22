from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 5020


class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"Hello, World!")


server = HTTPServer(("0.0.0.0", PORT), MyHandler)
server.serve_forever()
