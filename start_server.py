import http.server
import socketserver
import webbrowser
import threading
import os
import sys

PORT = 8000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class SafeHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

def open_browser():
    webbrowser.open(f"http://localhost:{PORT}")

def run_server():
    # Allow address reuse
    socketserver.TCPServer.allow_reuse_address = True
    try:
        with socketserver.TCPServer(("", PORT), SafeHandler) as httpd:
            print(f"\n[+] Portfolio server successfully started at http://localhost:{PORT}")
            print("[+] Press Ctrl+C in your command line or Enter in this window to stop the server.\n")
            httpd.serve_forever()
    except Exception as e:
        print(f"Error starting server: {e}")

if __name__ == "__main__":
    print("Starting your portfolio web server...")
    
    # Run the server in a daemon thread so it exits when the main thread ends
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()
    
    # Wait a second, then open browser
    import time
    time.sleep(1)
    open_browser()
    
    try:
        input("Press [Enter] at any time to close the server and exit...\n")
    except KeyboardInterrupt:
        print("\nExiting server.")
        sys.exit(0)
