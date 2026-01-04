"""
================================================================================
FILE: receiver.py
DESCRIPTION:  Server that acts as the receiver for data from the backend.
USAGE:        server = Receiver()
              server.start()
================================================================================
"""

import socket
import json

class Receiver:
    def __init__(self, host='127.0.0.1', port=8080):
        self.host = host
        self.port = port
        self.current_packet = {
            "type": "text", 
            "payload": "Pipeline Active. Waiting for data..."
        }
        self.running = False

    def _receive_full_request(self, client_socket):
        """Helper to ensure we get the full message."""
        client_socket.settimeout(0.5)
        data = b""
        try:
            while True:
                chunk = client_socket.recv(4096)
                if not chunk: break
                data += chunk
        except socket.timeout:
            pass
        return data

    def start(self):
        """Starts the infinite server loop."""
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((self.host, self.port))
        server_socket.listen(5)
        self.running = True
        
        print(f"--- PIPELINE SERVER RUNNING ON http://{self.host}:{self.port} ---")

        while self.running:
            try:
                client, addr = server_socket.accept()
                raw_request = self._receive_full_request(client)
                if not raw_request:
                    client.close()
                    continue

                request = raw_request.decode('utf-8', errors='ignore')

                # 1. HANDLE SENDER (POST /send)
                if request.startswith("POST /send"):
                    parts = request.split("\r\n\r\n", 1)
                    if len(parts) > 1:
                        try:
                            self.current_packet = json.loads(parts[1])
                            print(f"> Received: {self.current_packet.get('type')}")
                        except:
                            print("> Error: Invalid JSON")
                    client.sendall(b"HTTP/1.1 200 OK\r\nConnection: close\r\n\r\nSaved")

                # 2. HANDLE FRONTEND API (GET /data)
                elif request.startswith("GET /data"):
                    json_response = json.dumps(self.current_packet)
                    response = (
                        "HTTP/1.1 200 OK\r\n"
                        "Content-Type: application/json\r\n"
                        "Access-Control-Allow-Origin: *\r\n"
                        "Connection: close\r\n\r\n"
                        f"{json_response}"
                    )
                    client.sendall(response.encode('utf-8'))

                # 3. HANDLE BROWSER UI (GET /)
                else:
                    self._serve_dashboard(client)

                client.close()
            except Exception as e:
                print(f"Server Error: {e}")

    def _serve_dashboard(self, client):
        """Serves the HTML/JS Dashboard."""
        html = """
        <!DOCTYPE html>
        <html>
        <body style="font-family: monospace; text-align: center; padding: 40px; background: #f0f0f0;">
            <h1>Data Pipeline</h1>
            <div id="content" style="background: white; padding: 20px; border-radius: 10px; display: inline-block;">
                <h2 id="txt" style="display:none;"></h2>
                <img id="img" src="" style="max-width: 500px; display:none; border: 1px solid #ddd;"/>
            </div>
            <script>
                async function refresh() {
                    try {
                        let res = await fetch('/data');
                        let data = await res.json();
                        let txt = document.getElementById('txt');
                        let img = document.getElementById('img');

                        if (data.type === 'image') {
                            txt.style.display = 'none';
                            img.style.display = 'block';
                            img.src = "data:image/jpeg;base64," + data.payload;
                        } else {
                            img.style.display = 'none';
                            txt.style.display = 'block';
                            txt.innerText = data.payload;
                        }
                    } catch(e) {}
                }
                setInterval(refresh, 1000);
            </script>
        </body>
        </html>
        """
        response = f"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n{html}"
        client.sendall(response.encode('utf-8'))

if __name__ == "__main__":
    # RUN THE SERVER
    server = Receiver()
    server.start()
