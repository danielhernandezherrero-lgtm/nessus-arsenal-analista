\# Nessus — Cheat Sheet Profesional



\## Conceptos clave

\- \*\*Escaneo no autenticado:\*\* identifica servicios y vulnerabilidades visibles desde la red.

\- \*\*Escaneo autenticado:\*\* usa credenciales para validar parches y configuraciones locales.

\- \*\*Política:\*\* conjunto de configuraciones (targets, plugins, puertos, credenciales, etc.).



---



\## Comandos y administración con `nessuscli`



```bash

\\# Mostrar ayuda

sudo /opt/nessus/sbin/nessuscli --help



\\# Actualizar plugins

sudo /opt/nessus/sbin/nessuscli update --plugins



\\# Cambiar puerto o configuración del servidor

sudo /opt/nessus/sbin/nessuscli fix --port 8834



\\# Administrar licencias

sudo /opt/nessus/sbin/nessuscli fetch --register <ACTIVATION\\\_CODE>


