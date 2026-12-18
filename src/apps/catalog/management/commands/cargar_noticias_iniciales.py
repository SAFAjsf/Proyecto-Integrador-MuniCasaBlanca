from django.core.management.base import BaseCommand

from apps.catalog.models import Noticia


NOTICIAS = [
    {
        "titulo": "Fiesta Navideña de Casablanca: actividades familiares el 20 de diciembre",
        "resumen": (
            "El frontis del Centro Cultural recibirá una tarde gratuita de juegos, "
            "espectáculos infantiles y sorpresas el domingo 20 de diciembre."
        ),
        "contenido": (
            "La Municipalidad invita a las familias a la Fiesta Navideña 2026, programada "
            "para el domingo 20 de diciembre entre las 15:00 y las 20:00 horas en el "
            "frontis del Centro Cultural de Casablanca. La entrada es gratuita.\n\n"
            "La jornada contempla juegos inflables, taca tacas, mesas de aire, espacios "
            "para niños pequeños, pintacaritas, espectáculos infantiles, concursos y "
            "entrega de regalos.\n\n"
            "Consulta la publicación municipal antes de ir, por si cambia la programación."
        ),
        "categoria": Noticia.Categoria.EVENTOS,
        "fuente_url": "https://www.instagram.com/p/Dg8Q_X7BPjK/",
    },
    {
        "titulo": "Viñas Puertas Abiertas invita a conocer Kingston Family Vineyard",
        "resumen": (
            "La visita del martes 22 de diciembre propone conocer la historia de la viña "
            "y el proceso de elaboración de sus vinos."
        ),
        "contenido": (
            "La Oficina de Turismo de Casablanca y la Asociación de Empresarios "
            "Vitivinícolas del Valle de Casablanca convocan a una nueva experiencia "
            "de Viñas Puertas Abiertas en Kingston Family Vineyard.\n\n"
            "La publicación anuncia un recorrido para conocer la historia familiar de la "
            "viña, sus prácticas productivas y la elaboración de vinos, seguido de una "
            "degustación. El encuentro está previsto para el martes 22 de diciembre: "
            "salida a las 10:00 y regreso a las 12:00 horas, con punto de encuentro en "
            "el Centro Cultural de Casablanca.\n\n"
            "Revisa la publicación original y confirma disponibilidad de cupos con la "
            "organización antes de asistir."
        ),
        "categoria": Noticia.Categoria.ENOTURISMO,
        "fuente_url": "https://www.instagram.com/p/Dg-ubuxBbDk/",
    },
    {
        "titulo": "El III Encuentro de Turismo Casablanca abordó identidad e innovación",
        "resumen": (
            "Representantes públicos, privados y organizaciones locales compartieron "
            "propuestas para proyectar el turismo del territorio."
        ),
        "contenido": (
            "El III Encuentro de Turismo Casablanca 2026 reunió a actores del sector "
            "para conversar sobre la identidad local, la innovación y el futuro del destino.\n\n"
            "El programa trató la proyección de la Zona de Interés Turístico (ZOIT), "
            "la construcción de relatos turísticos propios y experiencias vinculadas "
            "a la pesca responsable. También se realizó un conversatorio con representantes "
            "de asociaciones gremiales.\n\n"
            "Según la Municipalidad, la jornada destacó la colaboración entre instituciones, "
            "emprendimientos y organizaciones como base para un turismo sostenible."
        ),
        "categoria": Noticia.Categoria.TURISMO,
        "fuente_url": (
            "https://municipalidadcasablanca.cl/index.php?Itemid=109&catid=8&"
            "id=1783:iii-encuentro-de-turismo-casablanca-2026-reunio-a-representantes-del-"
            "sector-para-reflexionar-sobre-la-identidad-y-el-futuro-turistico-del-territorio"
            "&option=com_content&view=article"
        ),
    },
]


class Command(BaseCommand):
    help = "Carga tres noticias verificadas como borradores para revisión municipal."

    def handle(self, *args, **options):
        creadas = 0
        for datos in NOTICIAS:
            _, nueva = Noticia.objects.get_or_create(
                fuente_url=datos["fuente_url"],
                defaults={k: v for k, v in datos.items() if k != "fuente_url"},
            )
            creadas += int(nueva)
        self.stdout.write(self.style.SUCCESS(f"{creadas} noticias nuevas en borrador."))
