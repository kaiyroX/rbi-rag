"""Download PDFs listed in urls.txt into data/raw/."""
import time
from pathlib import Path

import requests

HEADERS = {"User-Agent": "Mozilla/5.0 (student research project)"}


def read_urls(path: Path) -> list[str]:
    """Return non-empty, non-comment lines from a text file."""
    lines = path.read_text(encoding="utf-8").splitlines()
    return [ln.strip() for ln in lines if ln.strip() and not ln.strip().startswith("#")]


def filename_from_url(url: str) -> str:
    """Last part of the URL, without query string, ending in .pdf."""
    name = url.rstrip("/").split("/")[-1].split("?")[0]
    return name if name.lower().endswith(".pdf") else f"{name}.pdf"


def is_pdf(content: bytes) -> bool:
    return content.startswith(b"%PDF")


def download_pdf(url: str, out_dir: Path, timeout: float = 30) -> Path | None:
    """Download one PDF. Returns its path, or None if the response wasn't a PDF."""
    out_path = out_dir / filename_from_url(url)
    if out_path.exists():
        return out_path  # already downloaded: skip
    resp = requests.get(url, headers=HEADERS, timeout=timeout)
    resp.raise_for_status()  # turn 404/500 into an exception
    if not is_pdf(resp.content):
        return None
    out_path.write_bytes(resp.content)
    return out_path


def main() -> None:
    out_dir = Path("data/raw")
    out_dir.mkdir(parents=True, exist_ok=True)
    for url in read_urls(Path("urls.txt")):
        try:
            path = download_pdf(url, out_dir)
            print(f"OK   {path}" if path else f"SKIP not a PDF: {url}")
        except requests.RequestException as err:
            print(f"ERR  {url}: {err}")
        time.sleep(1)  # be polite to a government server


if __name__ == "__main__":
    main()