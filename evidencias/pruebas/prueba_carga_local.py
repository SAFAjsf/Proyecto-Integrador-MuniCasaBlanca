import csv
import math
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen

BASE_URL = "http://127.0.0.1:8000"
SALIDA = Path(__file__).resolve().parent

ESCENARIOS = [
    ("PC-01", 1, 20),
    ("PC-02", 5, 50),
    ("PC-03", 10, 100),
]

RUTAS = ["/", "/atractivos/"]

def solicitar(ruta):
    inicio = time.perf_counter()
    try:
        with urlopen(BASE_URL + ruta, timeout=10) as respuesta:
            codigo = respuesta.status
            respuesta.read()
        correcto = 200 <= codigo < 400
    except Exception:
        correcto = False
        codigo = "ERROR"

    duracion = (time.perf_counter() - inicio) * 1000
    return correcto, codigo, duracion

resultados = []

for ruta in RUTAS:
    for identificador, usuarios, cantidad in ESCENARIOS:
        print(f"\n{identificador} | {ruta}")
        print(f"Usuarios concurrentes: {usuarios}")
        print(f"Solicitudes: {cantidad}")

        inicio = time.perf_counter()

        with ThreadPoolExecutor(max_workers=usuarios) as executor:
            respuestas = list(executor.map(solicitar, [ruta] * cantidad))

        duracion_total = time.perf_counter() - inicio
        tiempos = sorted(r[2] for r in respuestas)
        exitos = sum(1 for r in respuestas if r[0])
        errores = cantidad - exitos

        promedio = sum(tiempos) / len(tiempos)
        indice_p95 = max(0, math.ceil(len(tiempos) * 0.95) - 1)
        p95 = tiempos[indice_p95]
        rps = cantidad / duracion_total

        print(f"Exitosas: {exitos}/{cantidad}")
        print(f"Errores: {errores}")
        print(f"Promedio: {promedio:.2f} ms")
        print(f"P95: {p95:.2f} ms")
        print(f"Rendimiento: {rps:.2f} solicitudes/s")

        resultados.append({
            "escenario": identificador,
            "ruta": ruta,
            "concurrencia": usuarios,
            "solicitudes": cantidad,
            "exitos": exitos,
            "errores": errores,
            "promedio_ms": round(promedio, 2),
            "p95_ms": round(p95, 2),
            "solicitudes_segundo": round(rps, 2),
        })

archivo = SALIDA / "resultados_carga.csv"

with archivo.open("w", newline="", encoding="utf-8-sig") as f:
    escritor = csv.DictWriter(f, fieldnames=resultados[0].keys())
    escritor.writeheader()
    escritor.writerows(resultados)

print(f"\nResultados guardados en: {archivo}")
