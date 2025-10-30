\# El Arsenal de un Analista — Nessus



Repositorio técnico colaborativo orientado a \*\*analistas de vulnerabilidades\*\*, centrado en el uso profesional y avanzado de \*\*Tenable Nessus\*\*.  



Este proyecto forma parte de la actividad \*\*"El Arsenal de un Analista"\*\*, del Módulo 6, y tiene como objetivo crear un recurso \*\*útil, técnico y reutilizable\*\* para la comunidad de ciberseguridad.



---



\## Objetivo



Proporcionar una \*\*guía práctica y profesional\*\* para el uso de Nessus en análisis de vulnerabilidades, incluyendo:

\- Configuración y ejecución de escaneos autenticados y no autenticados.

\- Exportación de resultados y automatización mediante API.

\- Buenas prácticas y flujo de trabajo recomendado.



---



\## Contenido



| Archivo | Descripción |

|----------|--------------|

| \[`cheat-sheet.md`](./cheat-sheet.md) | Lista de comandos, flags y configuraciones comunes. |

| \[`guia-rapida.md`](./guia-rapida.md) | Cuándo usar Nessus, cómo configurarlo, buenas prácticas y limitaciones. |

| \[`flujo-trabajo.md`](./flujo-trabajo.md) | Diagrama visual del proceso de análisis con Nessus. |

| \[`examples/nessus\_api\_exporter.py`](./examples/nessus\_api\_exporter.py) | Script de ejemplo para exportar reportes desde la API de Nessus. |

| \[`examples/sample\_policy.nessus`](./examples/sample\_policy.nessus) | Plantilla base de política para escaneos personalizados. |

| \[`assets/`](./assets/) | Carpeta para capturas de pantalla, diagramas o flujos visuales. |



---



\## Flujo de trabajo general

```mermaid

flowchart TD

&nbsp; A\[Descubrimiento de activos] --> B\[Escaneo de descubrimiento]

&nbsp; B --> C\[Inventario normalizado]

&nbsp; C --> D\[Escaneo de evaluación (no autenticado)]

&nbsp; D --> E\[Escaneo autenticado en hosts críticos]

&nbsp; E --> F\[Análisis y priorización de hallazgos]

&nbsp; F --> G\[Exportar reportes y crear tickets]

&nbsp; G --> H\[Remediación]

&nbsp; H --> I\[Reescaneo y validación]



