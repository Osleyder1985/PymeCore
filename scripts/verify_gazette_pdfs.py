#!/usr/bin/env python3
"""Download and verify GitHub issue PDF attachments; never commit source PDFs."""

from __future__ import annotations

import csv
import hashlib
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

OUT = Path("verification-output")
PDF_DIR = OUT / "pdf"
TEXT_DIR = OUT / "text-by-page"
MAX_BYTES = 100 * 1024 * 1024


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def download(name: str, url: str) -> Path:
    if not re.fullmatch(r"[A-Za-z0-9._-]+\.pdf", name, re.IGNORECASE):
        fail(f"Nombre de archivo no permitido: {name}")
    if not url.startswith("https://github.com/user-attachments/files/"):
        fail(f"Solo se aceptan enlaces públicos github.com/user-attachments/files/: {url}")

    target = PDF_DIR / name
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "PymeCore-Gazette-PDF-Verifier/1.0", "Accept": "application/pdf,*/*"},
    )
    try:
        with urllib.request.urlopen(request, timeout=90) as response, target.open("wb") as dst:
            content_type = response.headers.get("Content-Type", "")
            total = 0
            while True:
                chunk = response.read(1024 * 1024)
                if not chunk:
                    break
                total += len(chunk)
                if total > MAX_BYTES:
                    fail(f"{name}: supera el límite de {MAX_BYTES} bytes")
                dst.write(chunk)
            print(f"{name}: HTTP descargado; Content-Type={content_type}; bytes={total}")
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        fail(f"No se pudo descargar {name}: {exc}")

    if target.stat().st_size < 8 or b"%PDF-" not in target.read_bytes()[:1024]:
        target.unlink(missing_ok=True)
        fail(f"{name}: la respuesta no contiene una cabecera PDF válida")
    return target


def main() -> None:
    raw = os.environ.get("GAZETTE_FILES", "").strip()
    if not raw:
        raw = """goc-2024-o78_0.pdf|https://github.com/user-attachments/files/36050407/goc-2024-o78_0.pdf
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
 goc-2026-o99.pdf|https://github.com/user-attachments/files/36069396/goc-2026-o99.pdf"""
    entries = []
    for line in raw.splitlines():
        line = line.strip()
        if not line:
            continue
        if "|" not in line:
            fail(f"Línea inválida; se esperaba filename.pdf|URL: {line}")
        name, url = (part.strip() for part in line.split("|", 1))
        entries.append((name, url))
    if not entries:
        fail("No se recibieron archivos.")
    if len({name for name, _ in entries}) != len(entries):
        fail("Hay nombres de archivo duplicados.")

    PDF_DIR.mkdir(parents=True, exist_ok=True)
    TEXT_DIR.mkdir(parents=True, exist_ok=True)
    manifest = []

    for name, url in entries:
        path = download(name, url)
        info = subprocess.run(
            ["pdfinfo", str(path)], check=True, text=True, capture_output=True
        ).stdout
        pages_match = re.search(r"^Pages:\s+(\d+)\s*$", info, re.MULTILINE)
        if not pages_match:
            fail(f"{name}: pdfinfo no pudo determinar el número de páginas")
        pages = int(pages_match.group(1))
        if pages < 1:
            fail(f"{name}: PDF sin páginas")

        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        page_dir = TEXT_DIR / path.stem
        page_dir.mkdir(parents=True, exist_ok=True)
        for page in range(1, pages + 1):
            page_file = page_dir / f"page-{page:04d}.txt"
            with page_file.open("w", encoding="utf-8") as output:
                subprocess.run(
                    ["pdftotext", "-f", str(page), "-l", str(page), "-layout",
                     str(path), "-"],
                    check=True, text=True, stdout=output, stderr=subprocess.PIPE
                )

        manifest.append({
            "filename": name,
            "source_url": url,
            "bytes": path.stat().st_size,
            "pages": pages,
            "sha256": digest,
            "text_directory": str(page_dir),
        })
        print(f"OK {name}: pages={pages} sha256={digest}")

    with (OUT / "manifest.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(manifest[0].keys()))
        writer.writeheader()
        writer.writerows(manifest)

    with (OUT / "README.txt").open("w", encoding="utf-8") as handle:
        handle.write(
            "PymeCore - verificación de adjuntos PDF\n"
            "El SHA-256 identifica exactamente los bytes descargados en esta ejecución.\n"
            "No acredita por sí solo autenticidad, integridad previa ni correspondencia\n"
            "con el ejemplar oficial; cotejar emisor, edición, fecha, identificador y páginas.\n"
            "El texto por página facilita la revisión, pero no sustituye la inspección visual\n"
            "de páginas escaneadas, sellos, firmas, tablas o elementos gráficos.\n"
        )


if __name__ == "__main__":
    main()
