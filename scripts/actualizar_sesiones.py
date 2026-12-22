#!/usr/bin/env python3
"""Añade a sesiones.json las sesiones nuevas del canal de YouTube de Kuradorr.

Lee el feed RSS público del canal (sin clave de API), se queda con los vídeos
cuyo título sigue el formato de sesión:

    "<Género> Mix <Año> | <artistas> | <Serie> Vol. <N> <emoji>"

y añade las que no estén ya en sesiones.json. Las entradas existentes no se
tocan (salvo para rellenar campos vacíos), así que lo que edites a mano se
respeta. Solo usa la librería estándar de Python.
"""
import json
import re
import sys
import time
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

CHANNEL_ID = "UCja18KjQzCXsUKTcBGz7yiw"
FEED = f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL_ID}"
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "sesiones.json"

NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}
TITLE_RE = re.compile(r"^(?P<genero>.+?) Mix \d{4}\s*\|\s*(?P<artistas>.+?)\s*\|\s*(?P<serie>.+?) Vol\.?\s*(?P<vol>\d+)", re.I)


def slug(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def parse_feed(xml_bytes: bytes):
    root = ET.fromstring(xml_bytes)
    for entry in root.findall("a:entry", NS):
        vid = entry.findtext("yt:videoId", namespaces=NS)
        title = entry.findtext("a:title", namespaces=NS) or ""
        published = (entry.findtext("a:published", namespaces=NS) or "")[:10]
        m = TITLE_RE.match(title)
        if not (vid and m):
            continue  # Shorts, posts sueltos y vídeos que no son sesión
        serie = m["serie"].strip()
        # "Hard Dance Vol. 25 · Halloween Special" → serie sin el sufijo
        serie = re.sub(r"\s*[·|-].*$", "", serie)
        vol = int(m["vol"])
        yield {
            "youtube": vid,
            "serie": serie,
            "vol": vol,
            "genero": re.sub(r"^Best\s+", "", m["genero"].strip(), flags=re.I),
            "artistas": [a.strip() for a in m["artistas"].split(",") if a.strip() and a.strip().lower() != "3 artistas"],
            "fecha": published,
            "hearthis": f"https://hearthis.at/kuradorr/{slug(serie)}-v{vol}/",
        }


def leer_feed(intentos: int = 5, espera: int = 20) -> bytes:
    """Descarga el feed. YouTube falla a ratos, así que reintenta con pausas crecientes."""
    req = urllib.request.Request(FEED, headers={"User-Agent": "Mozilla/5.0 (compatible; kuradorr-web/1.0)"})
    for n in range(1, intentos + 1):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                feed = r.read()
            ET.fromstring(feed)  # a veces responde 200 con una página que no es el feed
            return feed
        except (OSError, ET.ParseError) as e:  # HTTPError y URLError son OSError
            error = f"{type(e).__name__}: {e}"
            print(f"Intento {n}/{intentos} fallido: {error}", flush=True)
            if n < intentos:
                time.sleep(espera * n)
    # Aviso visible en el resumen de la ejecución de GitHub Actions
    print(f"::error title=Sesiones no actualizadas::El feed de YouTube no responde ({error})")
    raise SystemExit(1)


def main() -> int:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    sesiones = data["sesiones"]
    by_id = {s.get("youtube"): s for s in sesiones}

    feed = leer_feed()

    cambios = 0
    for nueva in parse_feed(feed):
        actual = by_id.get(nueva["youtube"])
        if actual is None:
            sesiones.append(nueva)
            by_id[nueva["youtube"]] = nueva
            cambios += 1
            print(f"+ {nueva['serie']} Vol. {nueva['vol']} ({nueva['youtube']})")
            continue
        for k, v in nueva.items():
            if v and not actual.get(k):
                actual[k] = v
                cambios += 1
                print(f"~ {actual['serie']} Vol. {actual['vol']}: {k}")

    if not cambios:
        print("Sin sesiones nuevas.")
        return 0
    sesiones.sort(key=lambda s: s.get("vol", 0), reverse=True)
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
