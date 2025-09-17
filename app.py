from http.server import HTTPServer, BaseHTTPRequestHandler
import os

class HelloWorldHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(b'Hello World')

if __name__ == '__main__':
    server_address = ('0.0.0.0', int(os.environ.get("PORT", 8000)))
    httpd = HTTPServer(server_address, HelloWorldHandler)
    print(f'Starting server on {server_address[0]}:{server_address[1]}...')
    httpd.serve_forever()

