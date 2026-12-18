# Matriz de pruebas funcionales — Plataforma Turística de Casablanca

**Proyecto:** Proyecto Integrador — Municipalidad de Casablanca  
**Fecha de ejecución declarada:** 18-11-2026  
**Versión de referencia:** v1.0.2 (commit 69833d0)  
**Tipo:** verificaciones manuales de alto nivel y pruebas automatizadas  
**Entorno:** servidor de desarrollo Django local (`http://127.0.0.1:8000/`); sistema operativo Windows.  
**Responsable de las pruebas manuales:** equipo del proyecto (resultado comunicado por el usuario, sin acta individual firmada).  
**Estado de evidencias:** reporte manual de conformidad; capturas y detalles adicionales pendientes.

## 1. Protocolo de prueba manual

**Precondiciones generales:** servidor Django accesible localmente; catálogo de prueba disponible; acceso a la interfaz web; para PF-06, cuentas de prueba con perfiles pertinentes.  
**Método:** abrir la funcionalidad indicada, ejecutar las acciones de revisión y comparar su comportamiento con el resultado esperado.  
**Criterio de aprobación:** se observa el comportamiento funcional previsto, sin defectos reportados durante la verificación.  
**Registro:** los resultados obtenidos fueron comunicados como «Correcto» por el ejecutor. Las acciones pormenorizadas y las capturas no fueron aportadas, por lo que los resultados se documentan como **reportados**, no como observación independiente del revisor.

| ID | Módulo / verificación | Resultado esperado | Resultado obtenido (reportado) | Estado | Evidencia complementaria por adjuntar |
|---|---|---|---|---|---|
| PF-01 | Inicio y navegación | Acceso a las secciones principales; enlaces y menú utilizables | Inicio y navegación: Correcto | Aprobado (reportado) | Captura de inicio y navegación; lista de enlaces verificados |
| PF-02 | Catálogo turístico | Atractivos, categorías e imágenes visibles según publicación | Catálogo turístico: Correcto | Aprobado (reportado) | Capturas de listado, detalle y filtros, si corresponden |
| PF-03 | Clima | Consulta para Casablanca y Quintay; información legible | Clima: Correcto | Aprobado (reportado) | Capturas de ambas localidades; estado y fecha del pronóstico |
| PF-04 | Idiomas | Cambio entre español, inglés, portugués y francés sin pérdida funcional | Idiomas: Correcto | Aprobado (reportado) | Capturas comparativas en las cuatro lenguas; páginas revisadas |
| PF-05 | Adaptabilidad móvil | Presentación y navegación utilizables a 375 px y 768 px | Adaptabilidad móvil: Correcto | Aprobado (reportado) | Capturas con ancho visible; especificar dispositivo/viewport |
| PF-06 | Acceso municipal | Inicio de sesión y acceso a funciones según roles autorizados | Acceso municipal: Correcto | Aprobado (reportado) | Evidencia anonimizada de editor y administrador; acciones autorizadas y denegadas |

**Resumen:** 6 verificaciones manuales reportadas como correctas; 0 fallas reportadas. Esto no equivale a cobertura del 100 % de los escenarios posibles.

## 2. Registro de ejecución automatizada

**Comando:** `python manage.py test -v 2 --noinput`  
**Archivo de evidencia local:** `evidencias/pruebas/ejecucion_automatizada.txt`  
**Resultado comunicado:** 47 casos ejecutados; 47 aprobados; duración 6,260 segundos; sin fallos.  
**Grupos de casos identificados en el código:** 15 catálogo/API, 17 flujo editorial y 15 WeatherAPI.  
**Precisión de cobertura:** 100 % de aprobación sobre los 47 casos ejecutados, no 100 % de cobertura de código o requisitos.

## 3. Comparación y discrepancias

Para las seis verificaciones manuales no se informaron desviaciones entre lo esperado y lo obtenido. En la ejecución automatizada tampoco se registraron fallos. No se cuantificaron tiempos de respuesta ni se ejecutó una prueba de estrés dentro de este registro.

**Limitaciones:** no existe todavía una relación comprobada entre estos casos y todos los identificadores formales de requisitos del informe de diseño; tampoco se han incorporado capturas de ejecución manual ni un protocolo detallado por rol.

## 4. Recomendaciones para el cierre

1. Adjuntar capturas fechadas de PF-01 a PF-06, especialmente de los cuatro idiomas, los dos viewports y los roles municipales, sin mostrar contraseñas ni claves.
2. Asociar cada PF y cada caso automatizado con un requisito real del documento de análisis/diseño, sin inventar identificadores.
3. Ejecutar una prueba de carga controlada exclusivamente sobre el servidor local, con cantidad limitada de usuarios virtuales, y registrar latencias, errores, hardware y parámetros.
4. Verificar por separado configuraciones de producción: HTTPS, cookies seguras, HSTS y `DEBUG=False`; mantener documentadas las advertencias de `check --deploy`.
5. Preparar una tabla de hallazgos y decisiones: resultado esperado, resultado obtenido, discrepancia, causa probable, acción y revalidación. Si no hay discrepancias, declararlo explícitamente.
6. Incorporar esta matriz y los resultados completos en el informe final según su formato oficial.

## 5. Relación preliminar con la rúbrica

- **3.1.5.9 — Cobertura:** la batería actual cubre tres grupos automatizados y seis verificaciones manuales; falta trazabilidad total y pruebas de carga/borde complementarias.
- **3.1.5.10 — Ejecución:** existe salida detallada de las 47 pruebas y reporte de las seis verificaciones; faltan capturas/acta formal manual.
- **3.1.5.11 — Validación:** sin fallos reportados, pero aún falta consolidar análisis y limitaciones.
- **3.1.6.12 — Comparación:** esta matriz explicita lo esperado y lo reportado; no se identificaron discrepancias en estas ejecuciones.
- **3.1.6.13 — Recomendaciones:** se documentan acciones específicas y justificadas para la mejora continua.

**Nota metodológica:** la información de pruebas manuales procede del reporte del equipo, mientras que el resultado automatizado procede de la salida de consola compartida. Ninguna captura o medición no entregada se presenta como realizada.
