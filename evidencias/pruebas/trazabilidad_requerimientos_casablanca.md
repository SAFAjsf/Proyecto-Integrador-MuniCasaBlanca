# Matriz de trazabilidad de implementación y pruebas

**Proyecto:** Portal turístico de Casablanca — Proyecto Integrado, INACAP Valparaíso  
**Fecha de revisión:** 18 de noviembre de 2026  
**Versión examinada:** `v1.0.2` (`69833d0`)  
**Fuentes:** informe de diseño de solución (segunda entrega); código y README de `SAFAjsf/Proyecto-Integrador-MuniCasaBlanca` en `v1.0.2`; ejecución de pruebas y revisión manual comunicadas por el equipo.

## 1. Alcance y criterio de clasificación

Esta matriz **no presupone que todos los RF-01 a RF-16 del diseño inicial se implementaron**. El informe de diseño menciona un conjunto de funcionalidades más amplio y señala que la plataforma de destino y la administración de contenidos son prioritarias. Para la evaluación final se distingue entre:

- **Implementado y comprobado:** hay código y prueba automatizada o verificación manual informada.
- **Implementado, evidencia limitada:** hay código, pero el procedimiento o la evidencia de prueba no cubre suficientemente el caso completo.
- **Diseñado / no acreditado:** figura en el diseño, pero no se ha verificado en la versión examinada.
- **Por confirmar:** falta revisar la definición literal de la primera entrega para asignar un identificador exacto RF/RNF/HU.

Los identificadores RF/RNF indicados como **«asociación del diseño, sujeta a cotejo»** provienen de la tabla de Sprints de la segunda entrega, no de la tabla completa de requerimientos iniciales.

## 2. Trazabilidad funcional prioritaria

| Área y requisito verificable | RF/RNF según segunda entrega | Implementación de referencia | Evidencia de prueba | Estado y observación |
|---|---|---|---|---|
| Acceso a plataforma web de destino y navegación | RF-01, RF-02; RNF-01 a RNF-04 (asociación del Sprint 2, sujeta a cotejo) | `src/templates/index.html`, plantillas públicas y `src/config/urls.py` | PF-01: navegación correcta, informado el 18-11-2026 | Implementado; faltan capturas y matriz detallada de navegadores |
| Catálogo público y fichas de atractivos | RF-01, RF-02 (asociación del Sprint 2, sujeta a cotejo) | `src/apps/catalog/models.py`, `views.py`, `views_public.py`, API y plantillas | PF-02; pruebas automatizadas `test_atractivos_solo_publicados`, `test_detalle_atractivo_publicado`, `test_detalle_incluye_secciones`, `test_detalle_incluye_recomendaciones` | Implementado y comprobado en casos principales |
| Restringir publicaciones no aprobadas y categorías inactivas | Vinculación literal pendiente | `src/apps/catalog/views.py`, `views_public.py` | `test_detalle_atractivo_no_publicado`, `test_detalle_categoria_inactiva` | Implementado y comprobado |
| Imágenes y portada única por atractivo | Vinculación literal pendiente | `ImagenAtractivo`, `ImagenVersionAtractivo` y restricciones `UniqueConstraint` | `test_detalle_incluye_imagenes`, `test_no_permite_dos_portadas`, `test_api_incluye_fotografia` | Implementado y comprobado en las aserciones existentes |
| Acceso y gestión municipal con roles | RF-09, RF-13, RF-14; RNF-06 a RNF-09 (asociación del Sprint 3, sujeta a cotejo) | `src/apps/accounts`, `src/apps/catalog/permissions.py`, `views_gestion.py` | PF-06; `test_editor_no_accede_a_usuarios`, `test_editor_no_puede_aprobar` | Implementado, pero falta evidencia manual diferenciada por rol |
| Crear, editar y enviar versiones a revisión | RF-14 (asociación del Sprint 3, sujeta a cotejo) | `VersionAtractivo`, `views_editorial.py`, `services.py` | `test_editor_puede_crear_version`, `test_editor_puede_enviar_a_revision`, `test_version_pendiente_no_se_edita` | Implementado y comprobado |
| Solicitar correcciones, aprobar y publicar | RF-14 (asociación del Sprint 3, sujeta a cotejo) | Servicios y vistas editoriales | `test_administrador_puede_observar`, `test_editor_puede_corregir_y_reenviar`, `test_administrador_puede_publicar`, `test_no_permite_autoaprobacion` | Implementado y comprobado |
| Conservar versión anterior y retirar publicación | RF-14 (asociación del Sprint 3, sujeta a cotejo) | `Atractivo.version_publicada`, versiones y servicios | `test_conserva_version_anterior`, `test_administrador_puede_retirar_publicacion` | Implementado y comprobado |
| Registro de auditoría editorial | RNF-06 a RNF-09 (asociación del Sprint 3, sujeta a cotejo) | `src/apps/audit/models.py`; `registrar_evento()` | `test_registra_eventos_editoriales` | Implementado y comprobado para eventos editoriales; no afirmar auditoría general de sesiones fallidas |
| Consulta de clima Casablanca y Quintay | Identificador inicial por confirmar; funcionalidad complementaria implementada | `src/apps/weather/`, `src/templates/clima.html`, `src/static/js/clima.js` | PF-03; 15 pruebas de WeatherAPI, incluidos caché, errores y ocultamiento de clave | Implementado y comprobado; proveedor simulado en pruebas automatizadas |
| Interfaz disponible en cuatro idiomas | RNF exacto por confirmar | `src/static/js/translations.js`, `i18n.js` y plantillas | PF-04: correcto, informado | Implementado; prueba visual general, no auditoría automática de todas las cadenas |
| Adaptabilidad móvil | RNF-01 a RNF-04 (asociación del Sprint 2, sujeta a cotejo) | CSS responsive, plantillas | PF-05: correcto, informado; revisión a 375 y 768 px | Implementado y comprobado manualmente a nivel general; anexar capturas |

## 3. Funcionalidades contempladas en diseño que NO se deben presentar como entregadas sin verificación

| Tema presente en el informe de diseño | Evaluación documental actual | Tratamiento en informe final |
|---|---|---|
| Rutas autoguiadas, hitos y QR | El diseño las menciona; no hay evidencia aquí de implementación completa de ese flujo | No afirmar cobertura ni pruebas completas |
| Perfilamiento turístico y registros de prestadores | Diseño plantea casos de uso adicionales; el repositorio examinado se centra en visitantes y personal municipal | Diferenciar alcance diseñado de alcance ejecutado |
| Indicadores y analítica turística | Se mencionan en el plan inicial, sin prueba de funcionamiento en el código revisado | No contabilizar como implementados |
| Base de datos híbrida PostgreSQL + MongoDB | Propuesta de diseño; implementación examinada utiliza SQLite | Documentar decisión real y proyección futura |
| Selenium, Lighthouse, Locust/k6, Bandit, pip-audit, GitHub Actions | Herramientas citadas en plan de diseño; no acreditadas como ejecutadas en esta validación | Identificar pruebas realmente utilizadas: Django/unittest, verificación manual y script local Python |

## 4. Evidencias verificadas de calidad

| ID | Ejecución | Resultado obtenido | Archivo local comunicado |
|---|---|---|---|
| PA-01 | `python manage.py test -v 2 --noinput` | **47/47 aprobadas**, **6,260 s** | `evidencias/pruebas/ejecucion_automatizada.txt` |
| PF-01 a PF-06 | Navegación, catálogo, clima, idiomas, responsive y acceso municipal | **6/6 correctas**, según revisión manual del equipo | `evidencias/pruebas/matriz_pruebas_casablanca_2026-11-18.md` |
| PC-01 a PC-03 × 2 rutas | Script Python: 1/5/10 solicitudes concurrentes; 20/50/100 por ruta | **340/340 solicitudes exitosas**, cero errores | `evidencias/pruebas/resultados_carga.csv` y `ejecucion_carga.txt` |
| BD-01 | `check`, `showmigrations`, `makemigrations --check --dry-run`, introspección SQLite | Cero problemas de Django; 8 migraciones aplicadas; sin cambios; índices y restricciones inspeccionados | `evidencias/base_datos/` |
| SEG-01 | `python manage.py check --deploy` | 5 advertencias en desarrollo; 4 en comprobación posterior; aún falta endurecimiento HTTPS | `evidencias/seguridad/` |

### Resultados de carga: comparación explícita

**Criterios de referencia definidos para la prueba local:** 0 errores; latencia media < 1.000 ms; P95 < 2.000 ms. Son umbrales académicos preliminares, no compromisos contractuales de la Municipalidad.

| Página | Concurrencia | Peticiones | Media esperada | Media obtenida | P95 esperado | P95 obtenido | Errores | Evaluación |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `/` | 1 | 20 | < 1.000 ms | 25,37 ms | < 2.000 ms | 50,09 ms | 0 | Cumple |
| `/` | 5 | 50 | < 1.000 ms | 52,36 ms | < 2.000 ms | 70,02 ms | 0 | Cumple |
| `/` | 10 | 100 | < 1.000 ms | 100,13 ms | < 2.000 ms | 130,73 ms | 0 | Cumple |
| `/atractivos/` | 1 | 20 | < 1.000 ms | 56,25 ms | < 2.000 ms | 76,10 ms | 0 | Cumple |
| `/atractivos/` | 5 | 50 | < 1.000 ms | 239,41 ms | < 2.000 ms | 299,73 ms | 0 | Cumple |
| `/atractivos/` | 10 | 100 | < 1.000 ms | 438,09 ms | < 2.000 ms | 549,59 ms | 0 | Cumple |

**Interpretación:** no se observaron discrepancias respecto de los umbrales de aceptación en esta ejecución; sin embargo, se observó aumento del tiempo medio al aumentar la concurrencia, especialmente en el catálogo. No fue una prueba de saturación ni permite garantizar el desempeño en infraestructura de producción.

## 5. Brechas y plan de cierre para la rúbrica

1. **Identificación exacta RF/RNF/HU:** cotejar con el informe de requerimientos de primera entrega, que no está suficientemente disponible en las fuentes consultadas. Completar cada asociación sin suponer equivalencias.
2. **Evidencia gráfica:** guardar capturas de las seis verificaciones manuales, especialmente navegación a 375 y 768 px, idiomas y panel por rol; ocultar datos personales y sesiones.
3. **Resultados esperados/obtenidos:** conservar el log de pruebas automatizadas y el CSV de carga como anexos. Indicar que no hubo discrepancias en las pruebas ejecutadas, no que el sistema carezca de defectos.
4. **Mejora de rendimiento:** investigar consultas SQL y caché del catálogo, sin adjudicar causa hasta medir.
5. **Seguridad de producción:** registrar pendientes HTTPS, redirección, cookies `Secure`, HSTS y configuración de despliegue; no activar HSTS prematuramente en localhost.
6. **Cobertura:** distinguir aprobación de pruebas existentes (100%) de cobertura de todos los casos de uso (aún no demostrada). No asegurar pruebas de estrés hasta fallo sin ejecutarlas.
7. **Colaboración:** anexar historial Git, aportes por integrante y evidencias de revisiones, sin atribuir commits no comprobados.
8. **Formato de entrega:** cotejar este documento y el informe final con la plantilla oficial de tercera evaluación antes de afirmar cumplimiento total del criterio 15.

## 6. Recomendaciones basadas en resultados

- **R-01 (rendimiento):** instrumentar conteo de consultas y comparar latencia del catálogo antes/después de mejoras, dado que la media pasó de 56,25 ms (1 concurrente) a 438,09 ms (10 concurrentes).
- **R-02 (despliegue):** documentar configuración HTTPS y cookies seguras para producción, dadas las advertencias del chequeo de seguridad.
- **R-03 (verificación):** añadir pruebas reproducibles de navegación, permisos por rol e internacionalización para reducir la dependencia de listas de comprobación manuales.
- **R-04 (concurrencia):** considerar PostgreSQL y pruebas con servidor de producción para escenarios multiusuario, ya que SQLite no aporta bloqueo de filas `SELECT FOR UPDATE` equivalente.
- **R-05 (documental):** adaptar las especificaciones de diseño a la implementación efectiva, preservando el historial de decisiones de alcance.

## 7. Referencias de revisión

- Informe de Diseño de Solución para Proyecto Integrado, segunda entrega, especialmente secciones de planificación, datos, seguridad y plan de pruebas.
- Repositorio `SAFAjsf/Proyecto-Integrador-MuniCasaBlanca`, etiqueta `v1.0.2`.
- Registros locales de ejecución y verificación informados por el equipo el 18-11-2026.

> **Nota de integridad académica:** esta matriz es un análisis retrospectivo del alcance implementado. Requiere cotejo final con las definiciones literales de la primera entrega y con el formato oficial del informe final.
