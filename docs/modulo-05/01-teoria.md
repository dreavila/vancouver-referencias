---
modulo: 05
leccion: 1
titulo: "Gestores bibliográficos, PubMed y validación"
duracion_min: 75
nivel: 2
palabras_clave: [Zotero, Mendeley, EndNote, CSL, PubMed, Crossref, checklist]
referencias:
  - "National Library of Medicine. PubMed. https://pubmed.ncbi.nlm.nih.gov/"
  - "Crossref. API y búsqueda de metadatos. https://search.crossref.org/"
---

# Lección 1 — Gestores bibliográficos

## ¿Para qué sirven?
Los gestores resuelven el mayor dolor de Vancouver: la **renumeración**. Como los números siguen el orden de aparición, cualquier reordenamiento del texto exige re-numerar todo. Un gestor lo hace automáticamente.

| Gestor | Costo | Notas |
|---|---|---|
| Zotero | Gratis y de código abierto | Estilo CSL "Vancouver" integrado; complemento para Word/LibreOffice |
| Mendeley | Freemium | Buena integración con Word; ahora de Elsevier |
| EndNote | Pago | El más usado en instituciones; estilo Vancouver incluido |

## Estilos CSL y el estilo "Vancouver"
Los gestores modernos usan **CSL** (Citation Style Language). En Zotero: *Configuración → Citar → Estilos → buscar "Vancouver"* → activar. Es el mismo estilo que piden las revistas biomédicas; si la revista pide variantes (superíndice vs. paréntesis), elige el estilo CSL que la imite.

## El atajo de PubMed
PubMed ofrece para cada registro un botón **Cite** que exporta la referencia ya formateada en NLM/Vancouver. Es fiable para artículos indexados, pero **no confíes ciegamente**: revisa siempre la puntuación, el DOI y las páginas.

## Validación con Crossref
Para comprobar que un DOI es real: `https://doi.org/<DOI>` debe resolver. Para buscar metadatos y confirmar autores/título/año de un artículo: `https://search.crossref.org/` (o su API `api.crossref.org/works/<DOI>`).

## Errores típicos que introducen los gestores
- Campos mal mapeados (número de revista en el campo volumen y viceversa).
- Abreviaturas de revista incorrectas porque faltaba el ISSN del registro.
- Duplicación de páginas ("284-287" + "284-7").
- Preprints o versiones previas en lugar de la versión final publicada.
- Mezclar dos registros del mismo artículo (versión epub vs. impresa).

## Checklist de validación final (10 puntos)
1. Numeración en orden de primera aparición.
2. Toda cita del texto tiene referencia y viceversa.
3. Hasta 6 autores; "et al." desde el 7.º.
4. Puntuación canónica (punto, `;`, `:`, punto final).
5. Abreviaturas NLM correctas.
6. Volumen, número y páginas exactos.
7. DOI presente y resoluble.
8. Títulos en mayúscula de oración.
9. Fuentes electrónicas con [Internet], [cited] y URL.
10. Mismo estilo en TODA la lista (sin mezclas con APA/Harvard).

## Resumen
- Gestor bibliográfico = renumeración automática (Zotero gratis, estilo CSL Vancouver).
- PubMed botón Cite = buen punto de partida, siempre revisar.
- Crossref/doi.org = verificación objetiva de DOIs.
- La checklist de 10 puntos es la última barrera antes de enviar.

## Glosario
| Término | Definición |
|---|---|
| CSL | Citation Style Language: formato estándar de estilos de cita |
| Gestor bibliográfico | Software que almacena fuentes y genera citas/bibliografías |
| API de Crossref | Servicio que devuelve los metadatos reales de un DOI |

## Referencias
1. National Library of Medicine. PubMed [Internet]. Bethesda (MD): NLM; [cited 2026 Dec 2]. Available from: https://pubmed.ncbi.nlm.nih.gov/
2. Crossref. Search metadata [Internet]. Lynnfield (MA): Crossref; [cited 2026 Dec 2]. Available from: https://search.crossref.org/
