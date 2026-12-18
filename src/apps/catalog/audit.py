"""Snapshots of editorial content saved with new audit events."""

from .models import VersionAtractivo


def estado_de_version(version: VersionAtractivo) -> dict[str, str]:
    """Read persisted content, including the version's dependent rows."""
    return {
        "Nombre": version.nombre,
        "Descripción": version.descripcion,
        "Categoría": str(version.categoria),
        "Zona": version.get_zona_display(),
        "Dirección": version.direccion,
        "Imágenes": "\n".join(
            f"{imagen.pk}: {imagen.imagen.name} · {imagen.texto_alternativo} "
            f"· portada: {'sí' if imagen.es_portada else 'no'} · orden: {imagen.orden}"
            for imagen in version.imagenes.all()
        ),
        "Secciones": "\n".join(
            f"{seccion.pk}: {seccion.titulo} · {seccion.contenido} · orden: {seccion.orden}"
            for seccion in version.secciones.all()
        ),
        "Recomendaciones": "\n".join(
            f"{recomendacion.pk}: {recomendacion.texto} · orden: {recomendacion.orden}"
            for recomendacion in version.recomendaciones.all()
        ),
    }


def cambios_de_version(anterior: dict[str, str], actual: dict[str, str]) -> dict:
    return {
        campo: {"antes": valor, "despues": actual[campo]}
        for campo, valor in anterior.items()
        if valor != actual[campo]
    }
