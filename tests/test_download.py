from pathlib import Path

from download_pdfs import filename_from_url, is_pdf, read_urls


def test_filename_strips_query_and_adds_pdf() -> None:
    assert filename_from_url("https://x.org/files/abc.pdf?v=2") == "abc.pdf"
    assert filename_from_url("https://x.org/files/abc") == "abc.pdf"


def test_is_pdf_checks_magic_bytes() -> None:
    assert is_pdf(b"%PDF-1.7")
    assert not is_pdf(b"<html>")


def test_read_urls_skips_blanks_and_comments(tmp_path: Path) -> None:
    f = tmp_path / "urls.txt"
    f.write_text("# comment\n\nhttps://a.pdf\nhttps://b.pdf\n", encoding="utf-8")
    assert read_urls(f) == ["https://a.pdf", "https://b.pdf"]
    