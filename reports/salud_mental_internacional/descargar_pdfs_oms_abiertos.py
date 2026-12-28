#!/usr/bin/env python3
"""
Descarga documentos OMS cuya licencia CC BY-NC-SA 3.0 IGO se verificó
en la ficha editorial o en el propio PDF. Ejecutar desde la raíz del repo:
    py reports\\salud_mental_internacional\\descargar_pdfs_oms_abiertos.py

Los PDF se guardan en reports/salud_mental_internacional/pdf_licencia_abierta/.
El script comprueba firma PDF y calcula SHA-256. No descarga documentos cuya
licencia no se haya verificado ni elimina archivos existentes.
"""
from pathlib import Path
from urllib.request import Request, urlopen
from hashlib import sha256, md5
import csv
import time

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "reports" / "salud_mental_internacional" / "pdf_licencia_abierta"
OUT.mkdir(parents=True, exist_ok=True)

DOCUMENTS = [
    {
        "id": "SMI007",
        "year": 2011,
        "title": "Mental Health Atlas 2011",
        "filename": "OMS_Mental_Health_Atlas_2011_eng.pdf",
        "url": "https://iris.who.int/server/api/core/bitstreams/36661150-6887-4044-9887-d35784f74d0a/content",
        "expected_bytes": 7115413,
        "expected_md5": "ebc944b4bcc86c630a91bdd295fb4673",
        "license": "CC BY-NC-SA 3.0 IGO",
        "citation": "World Health Organization. Mental health atlas 2011. Geneva: WHO; 2011.",
    },
    {
        "id": "SMI014",
        "year": 2021,
        "title": "Mental Health Atlas 2020",
        "filename": "OMS_Mental_Health_Atlas_2020_eng.pdf",
        "url": "https://iris.who.int/server/api/core/bitstreams/912699ec-18d0-4b78-be50-366c2f8ec616/content",
        "license": "CC BY-NC-SA 3.0 IGO",
        "citation": "World Health Organization. Mental health atlas 2020. Geneva: WHO; 2021.",
    },
    {
        "id": "SMI024",
        "year": 2025,
        "title": "Mental Health Atlas 2024",
        "filename": "OMS_Mental_Health_Atlas_2024_eng.pdf",
        "url": "https://iris.who.int/server/api/core/bitstreams/5897b3c7-2848-47a7-ba22-0a7902342a81/content",
        "license": "CC BY-NC-SA 3.0 IGO",
        "citation": "World Health Organization. Mental health atlas 2024. Geneva: WHO; 2025.",
    },
    {
        "id": "SMI023",
        "year": 2025,
        "title": "World mental health today: latest data",
        "filename": "OMS_World_Mental_Health_Today_2025_eng.pdf",
        "url": "https://iris.who.int/server/api/core/bitstreams/31714489-1345-4439-8b37-6cbdc52e15ca/content",
        "license": "CC BY-NC-SA 3.0 IGO",
        "citation": "World Health Organization. World mental health today: latest data. Geneva: WHO; 2025.",
    },
]

def download(doc):
    path = OUT / doc["filename"]
    if path.exists() and path.stat().st_size > 0:
        data = path.read_bytes()
        if data.startswith(b"%PDF-"):
            print(f"YA EXISTE: {path.name}")
            return doc, path, sha256(data).hexdigest(), len(data)
        raise RuntimeError(f"El archivo existente no parece PDF: {path}")

    request = Request(doc["url"], headers={"User-Agent": "AcademicResearchCorpus/1.0", "Accept": "application/pdf"})
    with urlopen(request, timeout=90) as response:
        data = response.read()
        content_type = response.headers.get("Content-Type", "")
    if not data.startswith(b"%PDF-") or "application/pdf" not in content_type.lower():
        raise RuntimeError(
            f"Respuesta no PDF para {doc['id']} ({content_type}); no se guardó."
        )
    if doc.get("expected_bytes") and len(data) != doc["expected_bytes"]:
        raise RuntimeError(f"Tamaño inesperado para {doc['id']}: {len(data)} bytes.")
    if doc.get("expected_md5") and md5(data).hexdigest() != doc["expected_md5"]:
        raise RuntimeError(f"MD5 no coincide con el registro oficial para {doc['id']}.")
    path.write_bytes(data)
    digest = sha256(data).hexdigest()
    print(f"DESCARGADO: {path.name} ({len(data):,} bytes)")
    return doc, path, digest, len(data)

manifest = OUT / "manifest_sha256.csv"
rows = []
errors = []
for item in DOCUMENTS:
    try:
        doc, path, digest, size = download(item)
        rows.append({
            "id": doc["id"], "year": doc["year"], "title": doc["title"],
            "filename": path.name, "bytes": size, "sha256": digest,
            "license": doc["license"], "official_url": doc["url"],
            "suggested_citation": doc["citation"],
        })
        time.sleep(1)
    except Exception as exc:
        errors.append(f"{item['id']} {item['title']}: {exc}")
        print(f"ERROR: {errors[-1]}")

if rows:
    with manifest.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

print(f"\nPDF válidos: {len(rows)} de {len(DOCUMENTS)}")
print(f"Manifiesto SHA-256: {manifest}")
if errors:
    print("\nDescargas pendientes:")
    print("\n".join(errors))
    raise SystemExit(1)
