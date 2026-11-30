"""Convert an already-built Hugo public tree to work from file URLs."""
import os
from pathlib import Path
import re
from urllib.parse import urlsplit, urlunsplit

project = Path(__file__).resolve().parents[1]
public = project / "public"
base_url = re.compile(r'^baseURL\s*=\s*"([^"]+)"', re.M).search(
    (project / "config.toml").read_text(encoding="utf-8")
).group(1)
site = urlsplit(base_url)
attribute = re.compile(
    r"""(?P<attr>\b(?:href|src|poster|value|content)\s*=)(?P<quote>["'])(?P<url>[^"'\n]+)(?P=quote)"""
)

if not (public / "vi" / "index.html").is_file():
    raise SystemExit("Build the site with Hugo first to create public/vi/index.html.")

for page in public.rglob("*.html"):
    html = page.read_text(encoding="utf-8")

    def rewrite(match):
        raw = match["url"]
        meta_refresh = raw.startswith("0; url=")
        url = urlsplit(raw.removeprefix("0; url="))
        local_absolute = (not url.netloc and not url.scheme and url.path.startswith("/"))
        matches_base = (
            url.scheme == site.scheme and url.netloc == site.netloc
            and url.path.startswith(site.path)
        )
        if not (local_absolute or matches_base):
            return match[0]

        relative_path = url.path.removeprefix(site.path).lstrip("/")
        target = public / relative_path
        if target.is_dir():
            target /= "index.html"
        if not target.is_file():
            raise SystemExit(f"{page.relative_to(public)} links to missing local file {raw}")
        new_path = Path(os.path.relpath(target, page.parent)).as_posix()
        new_url = urlunsplit(("", "", new_path, url.query, url.fragment))
        if meta_refresh:
            new_url = "0; url=" + new_url
        return match["attr"] + match["quote"] + new_url + match["quote"]

    page.write_text(attribute.sub(rewrite, html), encoding="utf-8")
