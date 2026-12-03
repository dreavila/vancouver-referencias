#!/usr/bin/env python3
"""Inyecta reproductores de audio/video en el README de cada modulo.

Uso: python scripts/media.py
Escanea docs/modulo-*/audio/pista-*.mp3 y docs/modulo-*/video/*.mp4 y
actualiza (o crea) la seccion 'Recursos multimedia' del README del modulo,
delimitada por los marcadores <!-- media-start --> / <!-- media-end -->.
MkDocs copia los archivos estaticos pero NO genera reproductores: este
script es lo que hace audibles/visibles los mp3 y mp4 en la web.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
MARCA_INICIO = "<!-- media-start -->"
MARCA_FIN = "<!-- media-end -->"

def seccion_media(modulo):
    audios = sorted((DOCS / modulo / "audio").glob("pista-*.mp3"))
    videos = sorted(v for v in (DOCS / modulo / "video").glob("*.mp4") if not v.name.startswith("parte-"))
    if not audios and not videos:
        return None
    lineas = ["\n## Recursos multimedia\n", MARCA_INICIO]
    if audios:
        lineas.append("### Audio de las lecciones")
        lineas.extend(f'<audio controls src="audio/{a.name}"></audio>\n' for a in audios)
    if videos:
        lineas.append("### Video del modulo")
        lineas.extend(f'<video controls width="100%" src="video/{v.name}"></video>\n' for v in videos)
    lineas.append(MARCA_FIN)
    return "\n".join(lineas)

def main():
    cambios = 0
    for carpeta in sorted(DOCS.glob("modulo-*")):
        readme = carpeta / "README.md"
        if not readme.exists():
            continue
        sec = seccion_media(carpeta.name)
        if sec is None:
            continue
        texto = readme.read_text(encoding="utf-8")
        if MARCA_INICIO in texto and MARCA_FIN in texto:
            patron = re.escape(MARCA_INICIO) + ".*?" + re.escape(MARCA_FIN)
            nuevo = re.sub(patron, sec, texto, flags=re.DOTALL)
        elif "Recursos multimedia" not in texto:
            nuevo = texto.rstrip() + "\n" + sec + "\n"
        else:
            nuevo = texto
        if nuevo != texto:
            readme.write_text(nuevo, encoding="utf-8")
            cambios += 1
            print("OK " + str(carpeta.name) + "/README.md actualizado")
    print("Total README actualizados:", cambios)

if __name__ == "__main__":
    main()
