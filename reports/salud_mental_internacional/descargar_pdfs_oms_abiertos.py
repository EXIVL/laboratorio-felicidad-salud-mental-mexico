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
from hashlib import sha256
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
        "url": "https://apps.who.int/iris/bitstream/handle/10665/44697/9799241564359_eng.pdf?sequence=1",
        "license": "CC BY-NC-SA 3.0 IGO",
        "citation": "World Health Organization. Mental health atlas 2011. Geneva: WHO; 2011.",
    },
    {
        "id": "SMI014",
        "year": 2021,
        "title": "Mental Health Atlas 2020",
        "filename": "OMS_Mental_Health_Atlas_2020_eng.pdf",
        "url": "https://iris.who.int/bitstream/handle/10665/345946/9789240036703-eng.pdf?sequence=1",
        "license": "CC BY-NC-SA 3.0 IGO",
        "citation": "World Health Organization. Mental health atlas 2020. Geneva: WHO; 2021.",
    },
    {
        "id": "SMI024",
        "year": 2025,
        "title": "Mental Health Atlas 2024",
        "filename": "OMS_Mental_Health_Atlas_2024_eng.pdf",
        "url": "https://iris.who.int/bitstream/handle/10665/382452/9789240114487-eng.pdf?sequence=1",
        "license": "CC BY-NC-SA 3.0 IGO",
        "citation": "World Health Organization. Mental health atlas 2024. Geneva: WHO; 2025.",
    },
    {
        "id": "SMI023",
        "year": 2025,
        "title": "World mental health today: latest data",
        "filename": "OMS_World_Mental_Health_Today_2025_eng.pdf",
        "url": "https://iris.who.int/bitstream/handle/10665/382343/9789240113817-eng.pdf?sequence=1",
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

    request = Request(doc["url"], headers={"User-Agent": "AcademicResearchCorpus/1.0"})
    with urlopen(request, timeout=90) as response:
        data = response.read()
        content_type = response.headers.get("Content-Type", "")
    if not data.startswith(b"%PDF-"):
        raise RuntimeError(
            f"Respuesta no PDF para {doc['id']} ({content_type}); no se guardó."
        )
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
