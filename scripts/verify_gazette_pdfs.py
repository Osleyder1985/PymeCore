#!/usr/bin/env python3
"""Download and technically validate Gazette PDF attachments; source PDFs stay out of Git."""

from __future__ import annotations

import csv
import hashlib
import os
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path("verification-output")
PDF_DIR = OUT / "pdf"
TEXT_DIR = OUT / "text-by-page"
MAX_BYTES = 100 * 1024 * 1024
CHUNK_SIZE = 1024 * 1024
DOWNLOAD_TIMEOUT = 90
USER_AGENT = "PymeCore-Gazette-PDF-Verifier/1.1"

DEFAULT_FILES = """goc-2024-o78_0.pdf|https://github.com/user-attachments/files/36050407/goc-2024-o78_0.pdf
goc-2026-es12.pdf|https://github.com/user-attachments/files/36050425/goc-2026-es12.pdf
goc-2026-o78.pdf|https://github.com/user-attachments/files/36050426/goc-2026-o78.pdf
goc-2026-es1.pdf|https://github.com/user-attachments/files/36050453/goc-2026-es1.pdf
goc-2026-o71_0.pdf|https://github.com/user-attachments/files/36052050/goc-2026-o71_0.pdf
goc-2026-o97.pdf|https://github.com/user-attachments/files/36052062/goc-2026-o97.pdf
goc-2025-o99_1.pdf|https://github.com/user-attachments/files/36052091/goc-2025-o99_1.pdf
goc-2026-o98.pdf|https://github.com/user-attachments/files/36052350/goc-2026-o98.pdf
goc-2021-o94.pdf|https://github.com/user-attachments/files/36052711/goc-2021-o94.pdf
goc-2023-o21.pdf|https://github.com/user-attachments/files/36052710/goc-2023-o21.pdf
goc-2023-o90-_0.pdf|https://github.com/user-attachments/files/36052712/goc-2023-o90-_0.pdf
goc-2026-o95.pdf|https://github.com/user-attachments/files/36055967/goc-2026-o95.pdf
goc-2026-o62.pdf|https://github.com/user-attachments/files/36060366/goc-2026-o62.pdf
goc-2026-o69_0.pdf|https://github.com/user-attachments/files/36063135/goc-2026-o69_0.pdf
goc-2026-o99.pdf|https://github.com/user-attachments/files/36069396/goc-2026-o99.pdf
goc-2026-o94.pdf|https://github.com/user-attachments/files/36070006/goc-2026-o94.pdf
gaceta.pdf|https://github.com/user-attachments/files/36070098/gaceta.pdf"""


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def validate_filename(name: str) -> None:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*\.pdf", name, re.IGNORECASE):
        raise ValueError(f"Nombre de archivo no permitido: {name!r}")


def validate_attachment_url(url: str) -> None:
    parsed = urllib.parse.urlsplit(url)
    if (
        parsed.scheme != "https"
        or parsed.netloc.lower() != "github.com"
        or parsed.username is not None
        or parsed.password is not None
        or parsed.port is not None
        or not parsed.path.startswith("/user-attachments/files/")
        or parsed.query
        or parsed.fragment
    ):
        raise ValueError(
            "Solo se aceptan URL HTTPS de github.com/user-attachments/files/ "
            "sin credenciales, puerto, query ni fragmento."
        )


def parse_entries(raw: str) -> list[tuple[str, str]]:
    entries: list[tuple[str, str]] = []
    seen_names: set[str] = set()
    seen_urls: set[str] = set()
    for line_number, original in enumerate(raw.splitlines(), start=1):
        line = original.strip()
        if not line or line.startswith("#"):
            continue
        if "|" not in line:
            raise ValueError(
                f"Línea {line_number} inválida; se esperaba filename.pdf|URL."
            )
        name, url = (part.strip() for part in line.split("|", 1))
        validate_filename(name)
        validate_attachment_url(url)
        name_key = name.casefold()
        if name_key in seen_names:
            raise ValueError(f"Nombre de archivo duplicado: {name}")
        if url in seen_urls:
            raise ValueError(f"URL duplicada: {url}")
        seen_names.add(name_key)
        seen_urls.add(url)
        entries.append((name, url))
    if not entries:
        raise ValueError("No se recibieron archivos.")
    return entries


def download(name: str, url: str) -> tuple[Path, int, str, str]:
    target = PDF_DIR / name
    request = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT, "Accept": "application/pdf,*/*"},
    )
    digest = hashlib.sha256()
    total = 0
    prefix = bytearray()
    content_type = ""
    try:
        with urllib.request.urlopen(request, timeout=DOWNLOAD_TIMEOUT) as response:
            content_type = response.headers.get("Content-Type", "")
            declared_length = response.headers.get("Content-Length")
            with target.open("wb") as dst:
                while True:
                    chunk = response.read(CHUNK_SIZE)
                    if not chunk:
                        break
                    total += len(chunk)
                    if total > MAX_BYTES:
                        raise ValueError(
                            f"{name}: supera el límite de {MAX_BYTES} bytes."
                        )
                    if len(prefix) < 1024:
                        prefix.extend(chunk[: 1024 - len(prefix)])
                    digest.update(chunk)
                    dst.write(chunk)
            if declared_length and declared_length.isdigit():
                if total != int(declared_length):
                    raise ValueError(
                        f"{name}: tamaño descargado ({total}) distinto de "
                        f"Content-Length ({declared_length})."
                    )
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
        target.unlink(missing_ok=True)
        fail(f"No se pudo descargar {name}: {exc}")

    if total < 8 or b"%PDF-" not in prefix:
        target.unlink(missing_ok=True)
        fail(f"{name}: la respuesta no contiene una cabecera PDF válida.")
    return target, total, digest.hexdigest(), content_type


def command_output(command: list[str], filename: str) -> str:
    try:
        result = subprocess.run(
            command, check=True, text=True, capture_output=True, timeout=120
        )
        return result.stdout
    except subprocess.TimeoutExpired:
        fail(f"{filename}: el comando {' '.join(command[:1])} excedió 120 segundos.")
    except subprocess.CalledProcessError as exc:
        detail = (exc.stderr or exc.stdout or "").strip()
        fail(f"{filename}: {' '.join(command[:1])} falló: {detail}")
    return ""


def process_pdf(name: str, url: str) -> dict[str, object]:
    path, size, digest, content_type = download(name, url)
    info = command_output(["pdfinfo", str(path)], name)
    pages_match = re.search(r"^Pages:\s+(\d+)\s*$", info, re.MULTILINE)
    if not pages_match:
        fail(f"{name}: pdfinfo no pudo determinar el número de páginas.")
    pages = int(pages_match.group(1))
    if pages < 1:
        fail(f"{name}: PDF sin páginas.")

    page_dir = TEXT_DIR / path.stem
    page_dir.mkdir(parents=True, exist_ok=True)
    empty_pages = 0
    extracted_pages = 0
    for page in range(1, pages + 1):
        text_bytes = command_bytes(
            ["pdftotext", "-f", str(page), "-l", str(page), "-layout", str(path), "-"],
            name,
        )
        (page_dir / f"page-{page:04d}.txt").write_bytes(text_bytes)
        extracted_pages += 1
        if not text_bytes.decode("utf-8", errors="replace").strip():
            empty_pages += 1

    print(
        f"OK {name}: bytes={size} pages={pages} empty_text_pages={empty_pages} "
        f"sha256={digest} content_type={content_type or 'unspecified'}"
    )
    return {
        "filename": name,
        "source_url": url,
        "bytes": size,
        "pages": pages,
        "sha256": digest,
        "content_type": content_type,
        "text_directory": str(page_dir),
        "extracted_pages": extracted_pages,
        "empty_text_pages": empty_pages,
    }


def command_bytes(command: list[str], filename: str) -> bytes:
    try:
        result = subprocess.run(
            command, check=True, capture_output=True, timeout=120
        )
        return result.stdout
    except subprocess.TimeoutExpired:
        fail(f"{filename}: pdftotext excedió 120 segundos en una página.")
    except subprocess.CalledProcessError as exc:
        detail = exc.stderr.decode("utf-8", errors="replace").strip()
        fail(f"{filename}: pdftotext falló: {detail}")
    return b""


def main() -> None:
    raw = os.environ.get("GAZETTE_FILES", "").strip() or DEFAULT_FILES
    try:
        entries = parse_entries(raw)
    except ValueError as exc:
        fail(str(exc))

    PDF_DIR.mkdir(parents=True, exist_ok=True)
    TEXT_DIR.mkdir(parents=True, exist_ok=True)
    manifest = [process_pdf(name, url) for name, url in entries]
    fieldnames = list(manifest[0].keys())
    with (OUT / "manifest.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(manifest)

    total_pages = sum(int(row["pages"]) for row in manifest)
    empty_pages = sum(int(row["empty_text_pages"]) for row in manifest)
    total_bytes = sum(int(row["bytes"]) for row in manifest)
    with (OUT / "README.txt").open("w", encoding="utf-8") as handle:
        handle.write(
            "PymeCore - verificación técnica de adjuntos PDF\n"
            f"Archivos: {len(manifest)}; bytes: {total_bytes}; páginas: {total_pages}.\n"
            f"Extracciones por página: {total_pages}; páginas sin texto extraíble: {empty_pages}.\n"
            "Una página sin texto extraíble se informa para revisión/OCR; no implica por sí sola "
            "que el PDF sea inválido.\n"
            "El SHA-256 identifica exactamente los bytes descargados en esta ejecución.\n"
            "No determina por sí solo la procedencia oficial, autenticidad jurídica ni vigencia "
            "normativa.\n"
            "La extracción de texto no sustituye la inspección visual de páginas, sellos, "
            "firmas, tablas o elementos gráficos.\n"
        )
    if empty_pages:
        print(
            f"WARNING: {empty_pages} página(s) sin texto extraíble; revisar visualmente "
            "y valorar OCR."
        )


if __name__ == "__main__":
    main()
