"""Serve this project only on the local computer; no dependencies."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import os, webbrowser
os.chdir(Path(__file__).resolve().parent)
url='http://127.0.0.1:8765/'
try:
    server=ThreadingHTTPServer(('127.0.0.1',8765),SimpleHTTPRequestHandler)
except OSError as e:
    raise SystemExit(f'Port 8765 unavailable: {e}. Stop the other server and retry.')
print(f'Japanese Dojo: {url}\nPress Ctrl+C to stop. Use the same URL to retain progress.',flush=True)
webbrowser.open(url)
try: server.serve_forever()
except KeyboardInterrupt: pass
finally: server.server_close()
