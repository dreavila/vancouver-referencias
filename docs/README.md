# Referencias bibliográficas estilo Vancouver — Curso autogestionado

Curso práctico para aprender a citar y construir listas de referencias con
el estilo **Vancouver (ICMJE/NLM)**, el estándar numerado de las revistas
biomédicas. Todo el contenido vive en este repositorio y la web se publica
automáticamente en GitHub Pages.

## Cómo tomar el curso
1. Sigue `roadmap.md` y los módulos en orden (01 → 06).
2. Marca tu progreso en `progreso.md`.
3. Completa el quiz de cada módulo (≥ 80 %) y el proyecto final (módulo 06).
4. Al marcar el último hito, se genera tu certificado.

## Cómo producir/mejorar el curso
- Brief y metadatos: `curso.yml`
- Espec de estilo: `styleguide.md`
- Generación de contenido con sub-agentes: `DIRECTOR_PROMPT.md`
- Validación: `python scripts/validar.py`
- Multimedia: `scripts/tts.py` · `scripts/slides.py` · `scripts/ensamblar.py`
- `git push` → CI valida, construye con MkDocs y publica en GitHub Pages.
