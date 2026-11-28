"""Build the OTS library site with private parts and open it on this computer only.

Usage: python tools/serve_local.py [PORT]      (default port 8765)

Pulls nothing and publishes nothing: it builds from the local clones (this repo, plus the
private library if it is cloned beside it) into _site_local/, serves it at
http://127.0.0.1:PORT/ (reachable from this computer only) and opens the browser.
Run `git pull` in both repos first for the latest parts. Stop with Ctrl+C.
"""
import functools
import http.server
import os
import sys
import threading
import webbrowser

import build_site
from lib import ROOT, private_available

OUT = os.path.join(ROOT, "_site_local")


def main(argv):
    port = int(argv[1]) if len(argv) > 1 else 8765
    args = ["build_site.py"] + (["--with-private"] if private_available() else []) + [OUT]
    if not private_available():
        print("note: no private library beside this repo; showing public parts only")
    if build_site.main(args) != 0:
        return 1
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=OUT)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
    url = f"http://127.0.0.1:{port}/"
    print(f"serving {url}  (this computer only; Ctrl+C to stop)")
    threading.Timer(0.5, webbrowser.open, args=(url,)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
