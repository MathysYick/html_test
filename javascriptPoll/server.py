from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import threading
import os
import time

clients = []
current_value = "0"

HERE = os.path.dirname(os.path.abspath(__file__))

class Handler(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/":
            with open(os.path.join(HERE, "index.html"), "rb") as f:
                html = f.read()

            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(html)

        elif self.path == "/events":

            self.send_response(200)
            self.send_header("Content-type", "text/event-stream")
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Connection", "keep-alive")
            self.end_headers()

            clients.append(self.wfile)

            # Send current value immediately
            self.wfile.write(f"data: {current_value}\n\n".encode())
            self.wfile.flush()

            try:
                while True:
                    # print(".")
                    time.sleep(60)
            except:
                pass
        

    def do_POST(self):

        global current_value

        if self.path == "/update":

            length = int(self.headers["Content-Length"])
            data = self.rfile.read(length).decode()

            current_value = data

            print("New value:", current_value)

            # Send to all connected browsers
            dead_clients = []

            for client in clients:
                try:
                    client.write(f"data: {current_value}\n\n".encode())
                    client.flush()
                except:
                    dead_clients.append(client)

            for dc in dead_clients:
                clients.remove(dc)

            self.send_response(200)
            self.end_headers()
        elif self.path == "/team":
            length = int(self.headers["Content-Length"])
            data = self.rfile.read(length).decode()

            self.send_response(200)
            self.end_headers()

            print(data)


server = ThreadingHTTPServer(("0.0.0.0", 8000), Handler)

print("Server running on http://localhost:8000")

server.serve_forever()