import os
import sys
import webbrowser
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial


def run(port: int = 8000) -> None:
    # Serve the ./web folder as the document root
    base = os.path.dirname(os.path.abspath(__file__))
    web_dir = os.path.join(base, "web")
    Handler = partial(SimpleHTTPRequestHandler, directory=web_dir)

    # Bind to localhost (IPv4) so the printed URL is simple and clickable
    httpd = ThreadingHTTPServer(("127.0.0.1", port), Handler)

    url = f"http://localhost:{port}"
    print(f"Serving Sherlock Cipher Web at {url}")
    print("Press Ctrl+C to stop.")

    # Try opening the browser automatically (safe to ignore if it fails)
    try:
        webbrowser.open(url)
    except Exception:
        pass

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
        print("Server stopped.")


if __name__ == "__main__":
    # Optional: allow passing a custom port, e.g., `python serve_web.py 8080`
    port = 8000
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print(f"Invalid port: {sys.argv[1]} — using default {port}")
    run(port)
