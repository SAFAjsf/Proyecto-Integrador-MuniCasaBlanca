# INFORME FINAL DE IMPLEMENTACIÓN Y VALIDACIÓN
## Plataforma turística de Casablanca — Proyecto Integrado

**Institución:** INACAP Valparaíso  
**Entidad colaboradora:** Ilustre Municipalidad de Casablanca — área de turismo  
**Equipo:** Javier Ignacio Sepúlveda Flores; Thomas Olivares Cárdenas; Mauricio Garrido Contreras  
**Fecha de corte de las evidencias:** 18 de noviembre de 2026  
**Versión examinada:** `v1.0.2`, commit `69833d0`  
**Estado:** Borrador técnico para adecuar al formato oficial de la evaluación.

> **Control de alcance y evidencia.** Este informe describe exclusivamente los componentes acreditados de la versión implementada. Los resultados de las pruebas manuales fueron reportados por el equipo; las pruebas automatizadas y la carga cuentan con registros de consola. No debe interpretarse la aprobación de 47 pruebas como 100 % de cobertura de código ni de todos los requerimientos inicialmente propuestos.

## 1. Resumen ejecutivo

La solución implementada consiste en una plataforma web informativa para el turismo de Casablanca con catálogo de atractivos, páginas de patrimonio e historia, contenido de Quintay, viñas y noticias, cuatro idiomas en la interfaz, y consulta meteorológica para Casablanca y Quintay. Incorpora un panel municipal para autenticar usuarios, administrar roles, preparar borradores de atractivos, solicitar revisión, aprobar versiones, retirar publicaciones y registrar eventos editoriales.

Se implementó una arquitectura web integrada en Django con aplicaciones modulares `accounts`, `catalog`, `mediafiles`, `audit` y `weather`. La persistencia de la versión académica utiliza SQLite; las vistas utilizan plantillas HTML, CSS y JavaScript, y se expone una API REST para datos públicos. La configuración sensible se lee desde variables de entorno.

A la fecha de corte, el conjunto automatizado registra **47 pruebas aprobadas de 47 ejecutadas** en **6,260 segundos**. Se reportaron **6 de 6 comprobaciones funcionales manuales correctas**. Se ejecutaron además **340 solicitudes locales** sobre dos rutas públicas en seis escenarios de carga, **sin errores de solicitud**. Estos resultados respaldan el funcionamiento del alcance implementado, pero no equivalen a una certificación de preparación productiva.

## 2. Alcance y correspondencia con necesidades del negocio

### 2.1 Necesidad abordada

Centralizar y difundir información turística de Casablanca en un portal accesible, con procedimientos controlados para que el personal autorizado pueda mantener la información del destino sin publicar directamente cambios no aprobados.

### 2.2 Funcionalidades implementadas

- **Consulta pública:** navegación por secciones, ficha y listado de atractivos turísticos, imágenes, historia, Quintay, viñas, noticias y otros contenidos turísticos.
- **Experiencia de usuario:** presentación adaptable a resoluciones móviles y opciones de español, inglés, portugués y francés.
- **Información meteorológica:** pronóstico de tres días por WeatherAPI para Casablanca y Quintay, servido a través de Django, con normalización, validación de localidad y caché de 15 minutos.
- **Gestión municipal:** inicio de sesión y roles de editor, administrador y superusuario; gestión de versiones de contenido, revisión, observaciones, aprobación, retiro y eventos de auditoría.
- **Protección de información:** separación entre versiones en borrador y publicadas, restricciones de acceso a imágenes editoriales y configuración de secretos mediante `.env` excluido del repositorio.

### 2.3 Delimitación

El informe de diseño anterior contemplaba una visión más extensa (por ejemplo, rutas autoguiadas, QR, perfilamiento turístico, almacenamiento híbrido y herramientas automatizadas adicionales). **No se declaran como implementados ni probados** esos componentes al no formar parte del alcance funcional acreditado en `v1.0.2`. La elección final de SQLite también sustituye, en el entorno académico, la propuesta de PostgreSQL/MongoDB del documento de diseño. Esta diferencia debe exponerse como una adecuación del alcance y la infraestructura, no ocultarse.

## 3. Interfaces y cumplimiento funcional

El portal utiliza HTML5, CSS3 y JavaScript para páginas públicas, y plantillas Django para las vistas administrativas. El equipo informó resultados correctos para las seis comprobaciones manuales efectuadas el 18-11-2026:

| ID | Verificación | Esperado | Obtenido informado | Estado |
|---|---|---|---|---|
| PF-01 | Inicio y navegación | Acceder a las secciones y navegar sin fallos | Navegación correcta | Aprobado reportado |
| PF-02 | Catálogo turístico | Visualizar atractivos, categorías e imágenes | Catálogo correcto | Aprobado reportado |
| PF-03 | Clima | Consultar pronóstico para Casablanca y Quintay | Servicio correcto | Aprobado reportado |
| PF-04 | Idiomas | Cambiar entre ES, EN, PT y FR | Idiomas correctos | Aprobado reportado |
| PF-05 | Diseño adaptable | Usabilidad a 375 px y 768 px | Adaptabilidad correcta | Aprobado reportado |
| PF-06 | Acceso municipal | Autenticar y acceder al panel según rol | Acceso correcto | Aprobado reportado |

**Limitación de evidencia:** aún se deben anexar capturas identificadas por tamaño de pantalla y rol, además de precisar navegador y pasos reproducibles. La verificación general PF-06 no sustituye la prueba exhaustiva de cada combinación usuario/permiso.

## 4. Arquitectura e implementación

La implementación sigue una arquitectura monolítica modular en Django:

| Aplicación | Responsabilidad |
|---|---|
| `accounts` | Modelo de usuario municipal y configuración de grupos/permisos |
| `catalog` | Categorías, atractivos, versiones editoriales, imágenes, secciones y recomendaciones |
| `mediafiles` | Entrega controlada de recursos multimedia |
| `audit` | Registro de eventos editoriales |
| `weather` | Integración y normalización del servicio meteorológico |

Las principales tecnologías implementadas son Python 3.11, Django 5.2, Django REST Framework, SQLite, HTML5, CSS3, JavaScript y WeatherAPI. El proyecto usa Git/GitHub para control de versiones. El README documenta clonación, entorno virtual, dependencias, variables de entorno, migraciones, roles, creación de usuarios, carga de datos de demostración y ejecución del servidor.

### 4.1 Entorno reproducible

El procedimiento documentado es: clonar repositorio; entrar a `src`; crear y activar `.venv`; instalar `requirements.txt`; crear `.env` desde `.env.example`; ejecutar `migrate`, `configurar_roles` y, cuando proceda, `cargar_catalogo_demo`; iniciar servidor. La carga inicial de ocho atractivos contiene **datos de demostración** y requiere validación municipal antes de uso oficial.

Evidencia reciente: `python manage.py check` no indicó problemas; migraciones `catalog` (seis), `accounts` (una) y `audit` (una) aparecieron aplicadas; `makemigrations --check --dry-run` devolvió `No changes detected`.

## 5. Persistencia, relaciones e integridad

La auditoría consultó el esquema físico SQLite y verificó **11 modelos** de las aplicaciones `accounts`, `catalog` y `audit`, con **29 entradas** reportadas por la inspección de claves primarias, índices y restricciones. Este recuento incluye índices y claves primarias, no 29 optimizaciones independientes.

Se acreditó, entre otros mecanismos:

- Unicidad del nombre de `Categoria` y del `slug` de `Atractivo`.
- Relaciones indexadas entre atractivos, categorías y sus versiones.
- Restricción compuesta `(atractivo, numero_version)` para impedir versiones con numeración duplicada.
- Restricciones condicionales para limitar a una portada por atractivo y por versión, y a una versión editorial activa por atractivo.
- Relaciones desde eventos de auditoría hacia atractivo, versión y usuario.

La repetición de campos de contenido entre `Atractivo` y `VersionAtractivo` responde a la necesidad de conservar instantáneas editoriales y mantener visible la última versión aprobada durante la preparación de una nueva. Se trata de una duplicación funcional deliberada, que requiere justificar su consistencia mediante el proceso de publicación. No se afirma haber acreditado rigurosamente tercera forma normal de todas las relaciones ni «rendimiento excelente» sin mediciones SQL específicas.

En el acceso a datos se encontraron `select_related`, `prefetch_related`, agregaciones y transacciones atómicas. Se identificó `select_for_update`, cuyo efecto de bloqueo de filas **no es equivalente al de PostgreSQL en SQLite**; esto se consigna como limitación para escenarios concurrentes de edición.

## 6. Seguridad de implementación

Se observaron los siguientes controles: autenticación de Django, separación de roles, verificaciones de permisos en vistas y servicios de negocio, middleware CSRF, métodos POST para operaciones editoriales sensibles, validadores de contraseña (mínimo configurado de 10 caracteres), cookies de sesión `HttpOnly` y `SameSite=Lax`, claves leídas desde el entorno y manejo restringido de imágenes no publicadas.

Una ejecución de `python manage.py check --deploy` mostró inicialmente cinco advertencias: `W004` (HSTS), `W008` (redirección HTTPS), `W012` (cookie de sesión segura), `W016` (cookie CSRF segura) y `W018` (`DEBUG=True`). Una revisión posterior registró cuatro advertencias, sin `W018`. Deben documentarse la fecha y configuración exacta de cada ejecución antes de afirmar que quedó validado un perfil productivo.

**Conclusión de seguridad:** existen controles apropiados para el prototipo funcional, pero **no se declara listo para producción**: faltan TLS/HTTPS, definición operativa de HSTS, configuración de cookies seguras, infraestructura de despliegue y revisión adicional de autenticación HTTP Basic de la API, entre otros controles de operación.

## 7. Protocolo y ejecución de pruebas

### 7.1 Automatizadas

Comando: `python manage.py test -v 2 --noinput`. Resultado registrado el 18-11-2026: **47 pruebas ejecutadas, 47 correctas, 0 fallos, 6,260 s**. Distribución observada en el código:

| Grupo | Cantidad | Propósito principal |
|---|---:|---|
| Catálogo y API | 15 | Publicación, categorías, contenido, portada, `slug` |
| Flujo editorial | 17 | Roles, borradores, envío, observación, aprobación, historial y auditoría |
| Meteorología | 15 | Localidades, tres días, caché, errores, credenciales y métodos |
| **Total** | **47** | **100 % de aprobación de las ejecutadas** |

Las pruebas meteorológicas usan respuestas simuladas para verificar casos de éxito y error sin consumir la API externa durante el test automatizado. La tasa de aprobación no constituye una métrica de cobertura de líneas ni prueba que se verificaron todos los casos de uso del diseño inicial.

### 7.2 Manuales

Las comprobaciones PF-01 a PF-06 se registraron como correctas por el equipo. No se informaron discrepancias. Para un protocolo plenamente reproducible faltan anexar evidencia gráfica, configuración de navegador, pasos detallados y cuentas de prueba anonimizadas.

### 7.3 Carga local

**Instrumentación:** script Python estándar usando `ThreadPoolExecutor` y `urllib` con solicitudes GET a `http://127.0.0.1:8000/` y `/atractivos/`, atendidas por servidor de desarrollo Django.

**Criterios de aceptación preliminares, fijados para este ejercicio:** ningún error de solicitud, promedio menor a 1.000 ms y P95 menor a 2.000 ms.

| Ruta | Concurrencia | Solicitudes correctas | Promedio (ms) | P95 (ms) | Req/s | Errores |
|---|---:|---:|---:|---:|---:|---:|
| `/` | 1 | 20/20 | 25,37 | 50,09 | 39,19 | 0 |
| `/` | 5 | 50/50 | 52,36 | 70,02 | 92,42 | 0 |
| `/` | 10 | 100/100 | 100,13 | 130,73 | 95,04 | 0 |
| `/atractivos/` | 1 | 20/20 | 56,25 | 76,10 | 17,74 | 0 |
| `/atractivos/` | 5 | 50/50 | 239,41 | 299,73 | 20,61 | 0 |
| `/atractivos/` | 10 | 100/100 | 438,09 | 549,59 | 22,48 | 0 |

**Totales:** 340 solicitudes, 340 correctas y cero errores. Todos los escenarios cumplieron los umbrales preliminares. Las medidas reflejan tiempo de respuesta HTTP local; **no** incluyen la experiencia de carga completa del navegador ni tráfico público real.

## 8. Comparación y análisis de discrepancias

En el conjunto automatizado no hubo fallos reportados. En las seis verificaciones manuales no se informaron discrepancias. En los seis escenarios de carga, los valores observados cumplieron los límites propuestos. La ausencia de discrepancias con los umbrales de aceptación **no equivale** a ausencia de oportunidades de mejora.

El tiempo promedio de `/atractivos/` pasó de 56,25 ms con concurrencia 1 a 438,09 ms con concurrencia 10; el inicio, de 25,37 a 100,13 ms. La mayor latencia del catálogo representa un posible foco de optimización. **La causa todavía no está diagnosticada**: conviene medir consultas SQL y perfilado antes de atribuirla a la base de datos o a las imágenes.

El plan de diseño anterior anunciaba Selenium, Lighthouse, k6/Locust, Bandit, pip-audit, GitHub Actions y otras comprobaciones. La evidencia disponible corresponde a Django Test Framework, pruebas manuales y script Python de carga. No deben atribuirse ejecuciones de esas herramientas si no se realizaron.

## 9. Recomendaciones de mejora continua

| Prioridad | Recomendación | Hallazgo que la sustenta | Forma de verificar |
|---|---|---|---|
| Alta, antes de producción | Configurar HTTPS/TLS, cookies `Secure`, redirección y HSTS de forma gradual | Advertencias `check --deploy` | Ejecutar validación de despliegue en infraestructura de pruebas HTTPS |
| Alta, antes de producción | Definir respaldo, restauración, almacenamiento persistente y monitoreo | Entorno local académico con SQLite | Prueba documentada de restauración y monitoreo |
| Media | Perfilar consultas y vistas del catálogo; evaluar caché selectiva | Mayor latencia de `/atractivos/` | Comparar cantidad de consultas y P95 antes/después |
| Media | Evaluar PostgreSQL para operación simultánea editorial | Limitaciones de SQLite y `select_for_update()` | Pruebas de concurrencia con base de producción candidata |
| Media | Extender pruebas a navegador real, accesibilidad y diferentes dispositivos | Cobertura manual general, sin capturas exhaustivas | Registro de ejecución y evidencias identificadas |
| Media | Formalizar métricas de cobertura frente a requisitos priorizados | 47 pruebas exitosas no demuestran cobertura total | Matriz RF/RNF → HU → CP → evidencia |
| Media | Revisar necesidad de autenticación HTTP Basic para API | Configuración observada en DRF | Auditoría de configuración y pruebas con HTTPS |

## 10. Trabajo colaborativo y trazabilidad

El equipo está integrado por Javier Ignacio Sepúlveda Flores, Thomas Olivares Cárdenas y Mauricio Garrido Contreras. El diseño previo distribuye labores de backend y datos, coordinación ágil y frontend/prototipos/pruebas; la implementación se conserva en GitHub mediante ramas de desarrollo e integración. Para acreditar el máximo nivel del criterio de colaboración es recomendable anexar un historial de commits, revisiones o acuerdos de integración y evidencia de los aportes efectivos de cada integrante; los roles del documento inicial no bastan por sí solos para demostrar todas las contribuciones.

## 11. Matriz de trazabilidad prioritaria (provisional)

Los siguientes vínculos se derivan de la planificación del informe de diseño y deben cotejarse con la descripción literal de los RF/RNF de la primera entrega antes de fijar definitivamente sus identificadores:

| Requerimiento referenciado en el diseño | Alcance considerado | Evidencia de prueba |
|---|---|---|
| RF-01, RF-02; RNF-01 a RNF-04 | Portal público, navegación, catálogo y adaptabilidad | PF-01, PF-02, PF-05, pruebas de API y carga |
| RF-09, RF-13, RF-14; RNF-06 a RNF-09 | Acceso municipal, edición controlada, publicación y auditoría | PF-06, 17 pruebas editoriales, auditoría de seguridad |
| Servicio meteorológico incorporado | Localidades Casablanca/Quintay, manejo de errores y caché | PF-03, 15 pruebas meteorológicas |
| Experiencia multilingüe incorporada | ES/EN/PT/FR | PF-04 |

**Advertencia de trazabilidad:** no se declara cobertura total de RF-01 a RF-16 del diseño general; el cierre de esta matriz depende del alcance comprometido para la entrega y de la primera pauta de requerimientos.

## 12. Conclusiones

La versión `v1.0.2` demuestra una plataforma web turística operativa con administración editorial controlada y módulos claramente delimitados. Las pruebas automatizadas, funcionales y de carga local permiten acreditar estabilidad básica del alcance implementado, consistencia de migraciones y mecanismos de seguridad del aplicativo.

Los resultados de carga son favorables en el entorno ensayado, y el catálogo es el área que merece una revisión de rendimiento posterior. El sistema no debe presentarse como desplegado ni validado para producción: permanecen configuraciones de HTTPS, operación, respaldo y evaluación adicional de concurrencia.

El valor del proyecto reside en integrar información turística pública con un proceso municipal verificable de creación, revisión y publicación, conservando versiones y auditoría. El trabajo siguiente corresponde principalmente a cerrar la trazabilidad contra los requerimientos formalmente comprometidos, incorporar capturas y evidencias de colaboración y adaptar este documento a la plantilla de entrega oficial.

## 13. Índice de anexos y fuentes de evidencia

| Anexo | Ubicación esperada en el repositorio | Contenido |
|---|---|---|
| A-01 | `evidencias/base_datos/auditoria_bd_resultados.txt` | Modelos, campos e índices de SQLite |
| A-02 | `evidencias/base_datos/auditoria_sql_catalog.txt` | SQL de migración de catálogo |
| A-03 | `evidencias/seguridad/auditoria_desarrollo.txt` | Advertencias de despliegue en configuración de desarrollo |
| A-04 | `evidencias/seguridad/auditoria_produccion_preliminar.txt` | Segunda verificación preliminar |
| A-05 | `evidencias/pruebas/ejecucion_automatizada.txt` | Registro de 47 casos |
| A-06 | `evidencias/pruebas/matriz_pruebas_casablanca_2026-11-18.md` | Matriz manual |
| A-07 | `evidencias/pruebas/prueba_carga_local.py` | Protocolo reproducible de carga |
| A-08 | `evidencias/pruebas/ejecucion_carga.txt` | Registro de ejecución de carga |
| A-09 | `evidencias/pruebas/resultados_carga.csv` | Resultados numéricos |
| A-10 | `evidencias/pruebas/informe_rendimiento.md` | Análisis interpretativo de carga, si se guardó |
| A-11 | **Pendiente** | Capturas de navegación, dispositivos e interfaces administrativas |
| A-12 | **Pendiente** | Exportación de historial Git y evidencias de colaboración |

## 14. Checklist de cierre antes de entregar

- [ ] Confirmar la plantilla o formato base específico solicitado por el docente para el informe final.
- [ ] Incorporar portada, índice, numeración y anexos según el formato institucional.
- [ ] Cotejar correspondencia exacta entre RF/RNF y alcance comprometido; evitar afirmar cobertura del 100 % si no está demostrada.
- [ ] Adjuntar capturas de PF-01 a PF-06, especialmente responsive y roles.
- [ ] Registrar navegador, dimensiones, condiciones y fecha de las pruebas manuales.
- [ ] Añadir evidencia de contribuciones del equipo (Git y revisión de integración).
- [ ] Confirmar existencia y contenido de cada archivo indicado en la tabla de anexos.
- [ ] No incluir `.env`, claves, contraseñas, datos personales ni bases de datos locales en la entrega pública.
- [ ] Ejecutar `git status` y revisar cuidadosamente los archivos a incorporar antes de cualquier commit.
- [ ] Preparar defensa de decisiones: arquitectura Django, SQLite académico, flujo editorial, seguridad y límites de la prueba de carga.

---

**Fuentes de referencia para completar la versión definitiva:** Informe de Diseño de Solución de la segunda entrega; código y README de `v1.0.2`; salidas de pruebas y auditorías informadas en la sesión del 18-11-2026. El formato definitivo de la evaluación no fue aportado como plantilla independiente: se organizó este borrador para facilitar su adaptación a los quince criterios de rúbrica transcritos.
