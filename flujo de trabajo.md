\# Flujo de Trabajo — Nessus en un Entorno de Análisis



\## Descripción

Este flujo representa el ciclo de vida de un análisis de vulnerabilidades usando Nessus, desde el descubrimiento inicial hasta la verificación post-remediación.



---



```mermaid

flowchart TD

&nbsp; A\[Descubrimiento de activos] --> B\[Inventario validado]

&nbsp; B --> C\[Creación de política de escaneo]

&nbsp; C --> D\[Escaneo no autenticado]

&nbsp; D --> E\[Escaneo autenticado]

&nbsp; E --> F\[Análisis y triage de vulnerabilidades]

&nbsp; F --> G\[Exportación de reportes y comunicación con IT]

&nbsp; G --> H\[Aplicación de parches / mitigaciones]

&nbsp; H --> I\[Reescaneo de validación]

&nbsp; I --> J\[Reporte final y cierre]

