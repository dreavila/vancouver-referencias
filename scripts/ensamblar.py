#!/usr/bin/env python3
"""Ensambla video por lección: slides (imágenes) + audio -> mp4 vía FFmpeg.

Requisito: ffmpeg en PATH. Convención: cada pista-XX.mp3 dura el mismo
tiempo que la imagen slides/XX.png (o se usa duración del audio).
Uso: python scripts/ensamblar.py modulo-01
"""
import argparse, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("modulo"); args = ap.parse_args()
    mod = ROOT / "docs" / args.modulo
    audios = sorted((mod / "audio").glob("pista-*.mp3"))
    imgs = sorted((mod / "slides").glob("*.png"))
    if not audios: sys.exit("Sin audios. Corre primero scripts/tts.py")
    if not imgs: sys.exit("Sin imágenes. Genera slides como PNG o usa deck.html")

    partes = []
    for i, (a, img) in enumerate(zip(audios, imgs), 1):
        parte = mod / "video" / f"parte-{i:02d}.mp4"
        parte.parent.mkdir(exist_ok=True)
        # diapositiva estática durante la duración del audio
        subprocess.run(["ffmpeg", "-y", "-loop", "1", "-i", str(img), "-i", str(a),
                        "-c:v", "libx264", "-preset", "veryfast", "-tune", "stillimage",
                        "-c:a", "aac", "-shortest", str(parte)], check=True)
        partes.append(parte)
    lista = mod / "video" / "lista.txt"
    lista.write_text("".join(f"file '{p.name}'\n" for p in partes), encoding="utf-8")
    final = mod / "video" / f"{args.modulo}.mp4"
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0",
                    "-i", str(lista), "-c", "copy", str(final)], check=True,
                   cwd=final.parent)
    print(f"✓ {final}")

if __name__ == "__main__":
    main()
