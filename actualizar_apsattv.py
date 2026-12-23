#!/usr/bin/env python3
"""Descarga la lista pública de APSATTV y la guarda como eslg.m3u."""
from pathlib import Path
from urllib.request import Request, urlopen
from datetime import datetime, timezone
import sys

SOURCE_URL = "https://www.apsattv.com/eslg.m3u"
OUTPUT = Path("eslg.m3u")
REPORT = Path("actualizacion.txt")

def main():
    request = Request(
        SOURCE_URL,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; listalgtv-updater/1.0)",
            "Accept": "application/vnd.apple.mpegurl, audio/mpegurl, text/plain, */*",
        },
    )
    try:
        with urlopen(request, timeout=60) as response:
            content = response.read()
            status = getattr(response, "status", 200)
        if status != 200:
            raise RuntimeError(f"HTTP {status}")
        # Aceptar solo una lista M3U razonable; no reemplazar la copia válida por una página HTML.
        text = content.decode("utf-8-sig", errors="replace")
        if "#EXTM3U" not in text[:500]:
            raise RuntimeError("La respuesta no parece una lista M3U (#EXTM3U no encontrado).")
        entries = sum(1 for line in text.splitlines() if line.strip() and not line.lstrip().startswith("#"))
        if entries == 0:
            raise RuntimeError("La lista descargada no contiene direcciones de canales.")
        OUTPUT.write_text(text, encoding="utf-8")
        now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
        REPORT.write_text(
            f"Última actualización: {now}\nCanales/URLs detectadas: {entries}\nOrigen: {SOURCE_URL}\n",
            encoding="utf-8",
        )
        print(f"Lista actualizada: {entries} URLs")
    except Exception as exc:
        print(f"ERROR al actualizar APSATTV: {exc}", file=sys.stderr)
        raise

if __name__ == "__main__":
    main()
