"""
================================================================================
FILE: sender.py
DESCRIPTION:  Client class to send text/images to the pipeline.
USAGE:        client = Sender()
              client.send_text("Hello")
================================================================================
"""

import socket
import json
import base64

class Sender:
    def __init__(self, host='127.0.0.1', port=8080):
        self.host = host
        self.port = port

    def _transmit(self, packet):
        """Internal method to handle the socket connection."""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.connect((self.host, self.port))
            
            json_body = json.dumps(packet)
            request = (
                "POST /send HTTP/1.1\r\n"
                "Host: localhost\r\n"
                f"Content-Length: {len(json_body)}\r\n"
                "\r\n"
                f"{json_body}"
            )
            s.sendall(request.encode('utf-8'))
            s.close()
            print(f"[Client] Sent: {packet['type']}")
        except ConnectionRefusedError:
            print("[Client] Error: Server is not running.")

    def send_text(self, text):
        """Sends a text string to the dashboard."""
        self._transmit({"type": "text", "payload": text})

    def send_image(self, file_path):
        """Sends an image file to the dashboard."""
        try:
            with open(file_path, "rb") as f:
                b64_str = base64.b64encode(f.read()).decode('utf-8')
            self._transmit({"type": "image", "payload": b64_str})
        except FileNotFoundError:
            print(f"[Client] Error: File '{file_path}' not found.")

# ==============================================================================
# EXAMPLE USAGE
# ==============================================================================
if __name__ == "__main__":
    import time
    
    # 1. Create the client
    pipeline = Sender()

    # 2. Send Text
    pipeline.send_text("System initializing...")
    
    # 3. Send Image (uncomment to test)
    # pipeline.send_image("test.jpg")
