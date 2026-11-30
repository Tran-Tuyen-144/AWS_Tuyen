from functools import partial
from hashlib import sha256
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
from urllib.error import HTTPError
from urllib.request import urlopen
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


def check_response(base_url, path, expected_status, expected_type, original):
    try:
        response = urlopen(base_url + path, timeout=5)
    except HTTPError as error:
        response = error

    with response:
        if response.code != expected_status:
            raise RuntimeError(f"{path}: expected HTTP {expected_status}, got {response.code}")
        if response.headers.get_content_type() != expected_type:
            raise RuntimeError(f"{path}: unexpected content type")
        if original is not None and response.read() != original:
            raise RuntimeError(f"{path}: response content differs from the source")
        print(f"PASS {path} -> HTTP {response.code} ({expected_type})")


def main():
    source = Path(__file__).resolve().parent / "site"
    files = ("index.html", "assets/style.css")
    originals = {name: (source / name).read_bytes() for name in files}

    with TemporaryDirectory(prefix="static-site-lab-") as temp:
        workspace = Path(temp)
        package = workspace / "frontend-demo.zip"
        restored = workspace / "restored"

        with ZipFile(package, "w") as archive:
            for name, data in originals.items():
                archive.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)

        print("ZIP SHA-256:", sha256(package.read_bytes()).hexdigest())

        with ZipFile(package) as archive:
            archive.extractall(restored)

        for name, data in originals.items():
            if (restored / name).read_bytes() != data:
                raise RuntimeError(f"{name}: restored content differs from the source")
            print(f"PASS restore: {name}")

        handler = partial(SimpleHTTPRequestHandler, directory=str(restored))
        with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
            worker = Thread(target=server.serve_forever, daemon=True)
            worker.start()
            base_url = f"http://127.0.0.1:{server.server_port}"
            try:
                check_response(base_url, "/", 200, "text/html", originals["index.html"])
                check_response(
                    base_url, "/assets/style.css", 200, "text/css", originals["assets/style.css"]
                )
                check_response(base_url, "/missing.css", 404, "text/html", None)
            finally:
                server.shutdown()
                worker.join()

    print("PASS lab complete")


if __name__ == "__main__":
    main()
