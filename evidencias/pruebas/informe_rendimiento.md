# Informe de pruebas de carga y rendimiento

Proyecto: Plataforma Turística de Casablanca
Fecha: 18-11-2026
Versión evaluada: v1.0.2
Entorno: Django local, 127.0.0.1:8000

## Objetivo

Evaluar los tiempos de respuesta, estabilidad y rendimiento
del portal turístico bajo diferentes niveles de concurrencia.

## Metodología

Se utilizó un script Python con ThreadPoolExecutor y urllib
para ejecutar solicitudes HTTP GET contra dos rutas públicas.

Escenarios por ruta:
- PC-01: 1 solicitud concurrente, 20 solicitudes.
- PC-02: 5 solicitudes concurrentes, 50 solicitudes.
- PC-03: 10 solicitudes concurrentes, 100 solicitudes.

Criterios de aceptación preliminares:
- Cero errores.
- Tiempo promedio inferior a 1000 ms.
- Percentil 95 inferior a 2000 ms.

## Resultados

| Ruta | Concurrencia | Exitosas | Promedio (ms) | P95 (ms) | Solicitudes/s |
|---|---:|---:|---:|---:|---:|
| Inicio | 1 | 20/20 | 25.37 | 50.09 | 39.19 |
| Inicio | 5 | 50/50 | 52.36 | 70.02 | 92.42 |
| Inicio | 10 | 100/100 | 100.13 | 130.73 | 95.04 |
| Atractivos | 1 | 20/20 | 56.25 | 76.10 | 17.74 |
| Atractivos | 5 | 50/50 | 239.41 | 299.73 | 20.61 |
| Atractivos | 10 | 100/100 | 438.09 | 549.59 | 22.48 |

Total: 340 solicitudes exitosas y 0 errores.

## Análisis esperado versus obtenido

Los seis escenarios cumplieron los umbrales establecidos.
No se detectaron discrepancias respecto de los criterios
de aceptación de esta ejecución.

Se observó un incremento de latencia conforme aumentó
la concurrencia, especialmente en el catálogo turístico.
Este comportamiento constituye una oportunidad de
optimización, aunque no incumple los objetivos definidos.

## Recomendaciones

1. Analizar las consultas SQL del catálogo turístico.
2. Considerar estrategias de caché para consultas públicas.
3. Repetir las mediciones en un servidor de producción.
4. Evaluar PostgreSQL para escenarios de mayor concurrencia.
5. Ampliar la cobertura a más rutas y escenarios de carga.

## Limitaciones

Las mediciones corresponden al servidor local de desarrollo
Django, no a infraestructura productiva.

No se evaluó el punto de saturación del sistema.
No se incluyeron tiempos de renderizado del navegador,
descarga completa de recursos estáticos ni servicios externos.

## Evidencias

- prueba_carga_local.py
- ejecucion_carga.txt
- resultados_carga.csv
