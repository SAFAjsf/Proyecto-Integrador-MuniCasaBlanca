from django.apps import apps
from django.db import connection

for model in apps.get_models():
    if model._meta.app_label not in ("catalog", "accounts", "audit"):
        continue

    print(f"\nMODELO: {model._meta.label}")
    print(f"TABLA: {model._meta.db_table}")

    for campo in model._meta.fields:
        print(f"  CAMPO: {campo.name} | {campo.get_internal_type()}")

    with connection.cursor() as cursor:
        restricciones = connection.introspection.get_constraints(
            cursor, model._meta.db_table
        )

    for nombre, datos in restricciones.items():
        if datos.get("primary_key") or datos.get("unique") or datos.get("index"):
            print(f"  INDICE/RESTRICCION: {nombre} | {datos.get('columns')}")
