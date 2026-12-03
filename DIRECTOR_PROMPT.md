# Prompt director — pegar en Hermes para producir el curso

> Copia este bloque en una conversación con Hermes (desktop/CLI) y reemplaza
> los `[corchetes]` con los datos de tu curso. Hermes leerá `curso.yml`,
> `styleguide.md` y `_template/` y lanzará sub-agentes en paralelo.

---

Vas a producir el contenido completo del curso autogestionado "[título]".

PASO 1 — LEE EL CONTEXTO
- `docs/curso.yml` (brief: audiencia, niveles, módulos, evaluación).
- `docs/styleguide.md` (spec de estilo — OBLIGATORIA, no la modifiques).
- `docs/_template/` (plantilla que cada módulo debe respetar exactamente).
- `docs/roadmap.md` (orden y progresión de niveles).

PASO 2 — LANZA SUB-AGENTES EN PARALELO
Usa delegate_task con un sub-agente POR MÓDULO (máximo [4-5] a la vez,
agrupa en tandas si hay más módulos). Cada tarea DEBE incluir este contexto
cerrado, repetido para cada sub-agente:
  1. Ruta y contenido de `curso.yml` (solo la parte relevante a su módulo).
  2. Contenido completo de `styleguide.md`.
  3. Estructura exacta de `_template/` (los archivos que debe crear).
  4. Regla: "No modifiques ningún archivo fuera de tu carpeta de módulo."
  5. Contrato de salida: lista de archivos creados + decisiones de diseño +
     cualquier dato faltante marcado como [PENDIENTE].

PASO 3 — CONSOLIDA
Cuando terminen los sub-agentes:
- Revisa solapamientos y huecos entre módulos (vocabulario, numeración).
- Unifica el tono contra `styleguide.md`.
- Marca en cada módulo la duración estimada y los prerequisitos reales.
- Completa `roadmap.md` con los hitos concretos de cada nivel.

PASO 4 — VALIDA
Corre `python scripts/validar.py` y corrígelo hasta que pase sin errores.

PASO 5 — PRODUCCIÓN MULTIMEDIA (opcional, por lotes)
- Guiones de audio: `python scripts/tts.py modulo-NN`
- Diapositivas: `python scripts/slides.py modulo-NN --engine html`
- Ensamble de video: `python scripts/ensamblar.py modulo-NN`

CONTRATO DE SALIDA FINAL
1. Árbol de módulos creado (una línea por módulo).
2. Resultado de `validar.py` (adjuntar salida).
3. Lista de [PENDIENTE] que el editor humano debe completar.
4. Próximo paso sugerido (commit/revisión humana).
