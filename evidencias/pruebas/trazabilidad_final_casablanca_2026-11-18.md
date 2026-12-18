# Matriz de trazabilidad definitiva — Proyecto Integrado Casablanca

**Fecha:** 18 de noviembre de 2026  
**Código evaluado:** repositorio `SAFAjsf/Proyecto-Integrador-MuniCasaBlanca`, etiqueta `v1.0.2`  
**Documento fuente:** *Informe de Toma de Requerimientos para Proyecto Integrado*, primera entrega, apartados 2.2 y 2.3.  
**Alcance implementado:** portal de destino, catálogo, multimedia, gestión municipal/editorial, auditoría y servicio meteorológico.

## Criterio de clasificación

- **Verificado:** funcionalidad implementada y respaldada por prueba automatizada o verificación funcional reportada.
- **Parcial:** parte del requerimiento está implementada, pero faltan aspectos exigidos por su texto original o validaciones específicas.
- **Fuera del incremento:** requerimiento definido en la primera entrega que no forma parte de la implementación `v1.0.2`; no se presenta como desarrollado.
- **Pendiente de validación:** se observan mecanismos o estructura, pero no evidencia suficiente para afirmar cumplimiento integral.

La clasificación **no equivale** a porcentaje de cobertura de código ni a aceptación institucional de la Municipalidad.

## 1. Requerimientos funcionales originales

| Código | Denominación de la primera entrega | HU asociada | Estado en v1.0.2 | Evidencia / observación |
|---|---|---|---|---|
| RF-01 | Visualización de información turística | HU-01 | **Verificado en alcance del portal** | Portal y catálogo; PF-01, PF-02; pruebas API de atractivos publicados. La mención original a rutas se limita a los contenidos actualmente disponibles. |
| RF-02 | Visualización de contenido multimedia | HU-01, HU-03 | **Parcial** | Fotografías, secciones y contenido asociado a atractivos; pruebas de imágenes de catálogo. No se verificó multimedia asociado a hitos de rutas. |
| RF-03 | Consulta de rutas autoguiadas | HU-02 | **Fuera del incremento** | No se ha demostrado selección de rutas autoguiadas para Museo, Casco Histórico y Plaza de Armas. |
| RF-04 | Visualización de hitos de una ruta | HU-02, HU-03 | **Fuera del incremento** | No hay evidencia de hitos ligados a una ruta autoguiada implementada. |
| RF-05 | Navegación entre hitos | HU-02 | **Fuera del incremento** | No hay evidencia de navegación secuencial entre hitos. |
| RF-06 | Acceso mediante código QR | HU-03 | **Fuera del incremento** | No hay evidencia de códigos QR vinculados a hitos. |
| RF-07 | Visualización del mapa turístico digital | HU-04 | **Fuera del incremento** | No hay evidencia de mapa turístico interactivo integrado. |
| RF-08 | Consulta de puntos de interés | HU-04 | **Fuera del incremento** | No hay evidencia de selección de pines de un mapa interactivo. |
| RF-09 | Autenticación de prestadores turísticos | HU-05, HU-06 | **Fuera del incremento** | El login municipal no sustituye una cuenta y permisos específicos de prestador turístico. |
| RF-10 | Registro de información turística | HU-05 | **Fuera del incremento** | No se implementó el registro de variables de perfilamiento de turistas por prestadores. |
| RF-11 | Validación de datos ingresados | HU-05 | **Fuera del incremento específico** | Hay validaciones de contenido editorial, pero no validación de datos de perfilamiento turístico previstos por RF-11. |
| RF-12 | Gestión de registros del prestador | HU-06 | **Fuera del incremento** | No hay evidencia de registros por organización ni segregación entre prestadores. |
| RF-13 | Autenticación de administradores | HU-07, HU-08, HU-09 | **Verificado para gestión municipal** | PF-06; autenticación Django, controles de roles y pruebas de permisos editoriales. No implica validar módulos de análisis turístico no implementados. |
| RF-14 | Administración de contenido turístico | HU-07 | **Parcial** | Gestión de atractivos, imágenes, revisiones, aprobación, publicación, retiro y auditoría; 17 pruebas editoriales. El requerimiento original también incluye rutas e hitos, que no están implementados. |
| RF-15 | Consulta de información consolidada | HU-08 | **Fuera del incremento** | No existe evidencia de panel consolidado de perfilamiento de visitantes. |
| RF-16 | Visualización de indicadores turísticos | HU-09 | **Fuera del incremento** | No existe evidencia de indicadores turísticos construidos desde datos de visitantes. |

**Interpretación:** se verifican directamente dos requerimientos funcionales del incremento (RF-01 y RF-13), dos se encuentran parcialmente cubiertos (RF-02 y RF-14), y los doce restantes no deben declararse satisfechos en su redacción original. Estos conteos describen la **alineación con el alcance original completo**, no un defecto ni una métrica de calidad del incremento priorizado.

## 2. Requerimientos no funcionales originales

| Código | Denominación | Estado | Evidencia / limitación |
|---|---|---|---|
| RNF-01 | Compatibilidad con dispositivos móviles | **Verificación manual reportada** | PF-05 correcto en 375 y 768 px; faltan capturas archivadas y prueba en hardware físico. |
| RNF-02 | Usabilidad | **Verificación básica reportada** | PF-01/PF-02; no se registró prueba de usabilidad con usuarios representativos. |
| RNF-03 | Accesibilidad digital | **Pendiente de validación** | No hay auditoría WCAG 2.2 documentada. |
| RNF-04 | Rendimiento | **Verificado localmente, parcial respecto al requisito completo** | 340/340 HTTP exitosas, máximo 10 concurrencias, ambas rutas bajo 1.000 ms promedio y 2.000 ms P95; faltan conexiones móviles simuladas, descargas multimedia y entorno productivo. |
| RNF-05 | Disponibilidad | **Pendiente de validación** | Un ensayo local exitoso no demuestra disponibilidad continua ni SLA. |
| RNF-06 | Control de acceso basado en roles | **Parcial** | Roles editor/administrador y separación de contenido público respaldados por pruebas; no existen perfiles de prestadores. |
| RNF-07 | Protección de credenciales | **Verificado a nivel de implementación revisada** | Secretos en entorno y autenticación/almacenamiento de contraseñas Django; sin pentest independiente. |
| RNF-08 | Protección de comunicaciones | **Pendiente de implementación en despliegue** | Servidor local HTTP; `check --deploy` detectó advertencias relativas a HTTPS/cookies. No declarar HTTPS productivo. |
| RNF-09 | Protección y minimización de datos | **Fuera del incremento específico** | Perfilamiento de visitantes no implementado; existen controles generales de acceso, pero no validan tratamiento de datos de perfilamiento. |
| RNF-10 | Integridad de la información | **Parcial** | Restricciones únicas e índices, validaciones y pruebas editoriales; no sustituye pruebas completas de datos turísticos de perfilamiento. |
| RNF-11 | Respaldo de información | **Pendiente de evidencia** | Sin protocolo probado de backup/restauración ni programación automática verificada. |
| RNF-12 | Mantenibilidad y escalabilidad | **Estructura modular revisada; escalabilidad no demostrada** | Apps `accounts`, `catalog`, `audit`, `mediafiles`, `weather`; SQLite y servidor de desarrollo no prueban escalado productivo. |

## 3. Historias de usuario

| Historia original | Estado según evidencia |
|---|---|
| HU-01 Consulta de información turística | **Parcial respecto al texto completo:** portal, imágenes, navegación y móvil verificados; rutas autoguiadas no implementadas. |
| HU-02 Realización de rutas autoguiadas | Fuera del incremento. |
| HU-03 Acceso a contenido turístico asociado a un hito | Fuera del incremento. |
| HU-04 Exploración del mapa turístico digital | Fuera del incremento. |
| HU-05 Registro de información para el perfilamiento turístico | Fuera del incremento. |
| HU-06 Gestión de información registrada por el prestador | Fuera del incremento. |
| HU-07 Administración de contenidos turísticos | **Parcial respecto al texto completo:** administración editorial de atractivos verificada; rutas e hitos no implementados. |
| HU-08 Consulta del perfil consolidado del turista | Fuera del incremento. |
| HU-09 Visualización de indicadores para la toma de decisiones | Fuera del incremento. |

## 4. Matriz de evidencia técnica

| Evidencia | Comprobación | Resultado | Archivo local |
|---|---|---|---|
| PA-01 | Pruebas automatizadas de catálogo, editoriales y clima | **47/47 correctas** | `evidencias/pruebas/ejecucion_automatizada.txt` |
| PF-01 a PF-06 | Navegación, catálogo, clima, idiomas, responsive y acceso municipal | **6/6 correctas**, según revisión manual del equipo | `evidencias/pruebas/matriz_pruebas_casablanca_2026-11-18.md` |
| PC-01 a PC-03 | Inicio (`/`) con 1/5/10 concurrencias | 170/170 correctas, P95 máximo **130,73 ms** | `evidencias/pruebas/resultados_carga.csv` |
| PC-01 a PC-03 | Catálogo (`/atractivos/`) con 1/5/10 concurrencias | 170/170 correctas, P95 máximo **549,59 ms** | `evidencias/pruebas/resultados_carga.csv` |
| BD-01 | Estructura de datos, índices, restricciones y migraciones | Auditoría técnica local realizada | `evidencias/base_datos/auditoria_bd_resultados.txt` |
| SEG-01 | Revisiones de configuración Django | Advertencias de despliegue pendientes de resolver | `evidencias/seguridad/auditoria_produccion_preliminar.txt` |

**Nota metodológica:** el script de carga considera respuestas HTTP 2xx y 3xx exitosas. Para confirmar que cada página renderizó el contenido previsto se requiere una aserción semántica adicional, no solo el código de estado. Los resultados locales no son un ensayo de disponibilidad ni un escenario de producción.

## 5. Hallazgos, discrepancias y medidas

1. **Cambio de alcance documentado:** el levantamiento inicial abarcaba varias líneas de solución; la versión `v1.0.2` desarrolla principalmente portal y gestión de contenido. Presentar explícitamente el incremento priorizado y su justificación institucional.
2. **Validación funcional:** las seis verificaciones manuales no contienen por sí solas pasos detallados, capturas o identificación de navegador/usuario. Anexar acta de ejecución y evidencias de pantalla cuando estén disponibles.
3. **Carga:** incremento de latencia en catálogo de 56,25 a 438,09 ms de promedio al subir de 1 a 10 solicitudes concurrentes, sin errores. Revisar SQL, índices y caching antes de producción.
4. **Seguridad:** validar HTTPS, cookies seguras, HSTS, servidor productivo y `DEBUG=False` en un entorno de despliegue; no aplicar redirección SSL a ciegas en la sesión local.
5. **Accesibilidad y respaldo:** incorporar pruebas WCAG y restauración real de copia de seguridad para completar los RNF respectivos.
6. **Defensa técnica:** explicar que `47/47` representa éxito del conjunto ejecutado, **no** cobertura total de requisitos ni cobertura de líneas de código.

## 6. Texto sugerido para el informe final

> La trazabilidad entre el levantamiento inicial y el incremento implementado permite identificar tanto los requerimientos cubiertos como los aspectos postergados. Se verificó el funcionamiento del portal turístico, el catálogo multimedia, la autenticación municipal y el flujo editorial mediante pruebas automatizadas y funcionales. Asimismo, se evaluó la capacidad de respuesta local bajo concurrencia controlada. La versión entregada se concentra en la plataforma de destino y su administración de contenidos; no incorpora el sistema de rutas autoguiadas, el mapa turístico interactivo ni el perfilamiento del turista previstos en el levantamiento de alcance general. Esta diferenciación preserva la consistencia entre los requerimientos originales, la implementación real y las pruebas efectivamente realizadas.

## 7. Fuentes documentales

- *Informe de Toma de Requerimientos para Proyecto Integrado*, primera entrega: historias de usuario (§2.2), RF-01 a RF-16 (§2.3.1) y RNF-01 a RNF-12 (§2.3.2).
- *Informe de Diseño de Solución para Proyecto Integrado*, segunda entrega: planificación de plataforma pública, gestión editorial y diseño de pruebas.
- Repositorio GitHub, versión `v1.0.2`, README y pruebas automatizadas.
- Evidencias locales registradas por el equipo el 18 de noviembre de 2026.
