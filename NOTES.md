# NOTES

A log of what I did, what broke, and what I learned.

## 2026-12-11 / 12 — Phase 0, Week A (Python + Git)

### Done
- Set up Python 3.14 venv, installed requests and pytest, saved requirements.txt
- Git installed, repo pushed to github.com/kaiyroX/rbi-rag
- Wrote download_pdfs.py (reads urls.txt, downloads PDFs to data/raw/)

### Problems and fixes
- **`source` not found:** I was in PowerShell. Activate with `.\.venv\Scripts\Activate.ps1`.
- **venv had `bin` instead of `Scripts`:** `python` was MSYS2's Python, which can't use PyPI wheels. Fix: installed official Python 3.14 and created the venv with `py -3.14 -m venv .venv`.
- **Python 3.13 no longer gets regular binary installers** (PEP 719). Chose 3.14 after checking faiss-cpu has 3.14 Windows wheels.
- **Script said "SKIP not a PDF" for valid RBI PDF links:** server returned HTML (status 200). Found by printing status, content type and first bytes. Tested 6 header combinations: default requests headers work, a Chrome User-Agent works, but my made-up User-Agent "Mozilla/5.0 (student research project)" was rejected. Accept and Referer made no difference. Fix: removed custom headers.

### Lessons
- A 200 status does not mean you got the file. Check the content (`%PDF`).
- When a script fails silently, print what it actually received.
- My first guess (server needs browser headers) was wrong. Testing one variable at a time showed the real cause: my own fake User-Agent.

### Next
- Collect 20 different RBI PDF links, run the downloader
- Write the 3 tests myself, then get `3 passed`