\# Guía Rápida de Operación — Nessus



\## ¿Cuándo usar Nessus?

\- Auditorías periódicas de vulnerabilidades.

\- Evaluaciones de seguridad previas a despliegues.

\- Validación post-parcheo o hardening.

\- Detección de configuraciones inseguras.



---



\## Tipos de escaneo



| Tipo | Descripción | Requiere credenciales |

|------|--------------|----------------------|

| Discovery | Detecta hosts activos y servicios. | ❌ |

| Basic Network Scan | Detección superficial de vulnerabilidades. | ❌ |

| Credentialed Scan | Evalúa vulnerabilidades locales y parches. | ✅ |

| Web Application | Pruebas OWASP básicas sobre puertos HTTP/HTTPS. | Opcional |



---



\## Flujo recomendado



1\. \*\*Identificar activos y alcance.\*\*

2\. \*\*Seleccionar política de escaneo adecuada.\*\*

3\. \*\*Configurar credenciales (si aplica).\*\*

4\. \*\*Ejecutar el escaneo y esperar la finalización.\*\*

5\. \*\*Analizar hallazgos (CVSS, impacto, facilidad de explotación).\*\*

6\. \*\*Exportar resultados y comunicar con IT.\*\*

7\. \*\*Realizar reescaneo tras remediación.\*\*



---



\## Buenas prácticas

\- Ejecutar los escaneos fuera de horario productivo.  

\- Documentar cada política (nombre, objetivo, alcance, tipo).  

\- Mantener \*\*plugins y políticas actualizadas\*\*.  

\- No usar credenciales con permisos excesivos.  

\- Revisar los falsos positivos antes de generar tickets.



---



\## Limitaciones

\- Los escaneos no autenticados pueden \*\*omitir vulnerabilidades locales\*\*.  

\- Nessus no reemplaza un pentest manual ni detecta lógicas de negocio.  

\- Algunos plugins pueden afectar servicios sensibles (revisar impacto antes).



---



\## Integración CI/CD (ejemplo)

Usa la \*\*API de Nessus\*\* para lanzar escaneos desde pipelines DevSecOps.  

Ejemplo:  

```bash

python examples/nessus\_api\_exporter.py

