# Guía de estilo (obligatoria para todos los sub-agentes)

## Tono y forma
- Español neutro, directo, sin tecnicismos innecesarios.
- Segunda persona ("tú" / "usted" según audiencia — definirlo en curso.yml).
- Cada lección: objetivo explícito al inicio y resumen al final.
- Longitud: teoría ≤ 1200 palabras por lección; ejercicios con solución.

## Formato
- Markdown con frontmatter YAML (ver `_template/01-teoria.md`).
- Toda afirmación clínica/técnica con referencia citada (DOI o URL) en la sección `referencias`.
- Nombres de archivo: `NN-capitulo.md` (NN = orden de dos dígitos).
- No inventar cifras ni estudios: si falta el dato, dejarlo `[PENDIENTE: …]`.

## Ejercicios y evaluación
- 3 niveles: básico / intermedio / avanzado (etiquetar `[basico]` etc.).
- Soluciones en `03-ejercicios.md` al final, bajo `<!-- soluciones -->`.
- Quiz en `04-evaluacion.md` con formato de respuesta abajo.

## Accesibilidad
- Alternativa textual para cada imagen (`![](...)` con alt descriptivo).
- Guiones de audio separados en `audio/` (150 palabras/min ≈ 1 min/150 palabras).
