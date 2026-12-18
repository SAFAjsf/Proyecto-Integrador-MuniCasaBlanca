from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.files.base import ContentFile
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from django.test import override_settings
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit

from .models import Noticia, NoticiaPublicada


class NoticiasTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        editor_group = Group.objects.create(name="Editores de contenido")
        admin_group = Group.objects.create(name="Administradores")
        user_model = get_user_model()
        cls.editor = user_model.objects.create_user(username="editor", password="ClaveSegura123!")
        cls.editor.groups.add(editor_group)
        cls.admin = user_model.objects.create_user(username="adminmunicipal", password="ClaveSegura123!")
        cls.admin.groups.add(admin_group)
        cls.noticia = Noticia.objects.create(
            titulo="Primera noticia", resumen="Resumen inicial", contenido="Párrafo uno\n\nPárrafo dos",
            categoria=Noticia.Categoria.CULTURA,
            fuente_url="https://municipalidadcasablanca.cl/noticia-prueba",
        )

    def test_borrador_no_aparece_en_api(self):
        response = self.client.get(reverse("noticia-list"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), [])

    def test_editor_puede_redactar_pero_no_publicar(self):
        self.client.force_login(self.editor)
        response = self.client.post(reverse("noticia_crear"), {
            "titulo": "Segunda noticia", "resumen": "Otro resumen", "contenido": "Contenido",
            "categoria": Noticia.Categoria.EVENTOS,
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Noticia.objects.count(), 2)
        response = self.client.post(reverse("noticia_publicar", args=[self.noticia.pk]))
        self.assertEqual(response.status_code, 403)
        self.assertEqual(self.client.get(reverse("noticia_publicar", args=[self.noticia.pk])).status_code, 405)

    def test_publicacion_congela_el_contenido_hasta_siguiente_aprobacion(self):
        self.client.force_login(self.admin)
        self.client.post(reverse("noticia_publicar", args=[self.noticia.pk]))
        response = self.client.get(reverse("noticia-list"))
        self.assertEqual(response.json()[0]["titulo"]["es"], "Primera noticia")
        self.assertEqual(response.json()[0]["contenido"]["es"], ["Párrafo uno", "Párrafo dos"])
        self.assertEqual(response.json()[0]["fuente_url"], "https://municipalidadcasablanca.cl/noticia-prueba")
        self.client.force_login(self.editor)
        self.client.post(reverse("noticia_editar", args=[self.noticia.pk]), {
            "titulo": "Título corregido", "resumen": "Nuevo resumen", "contenido": "Nuevo contenido",
            "categoria": Noticia.Categoria.TURISMO,
        })
        self.assertEqual(self.client.get(reverse("noticia-list")).json()[0]["titulo"]["es"], "Primera noticia")
        self.client.force_login(self.admin)
        self.client.post(reverse("noticia_publicar", args=[self.noticia.pk]))
        self.assertEqual(self.client.get(reverse("noticia-list")).json()[0]["titulo"]["es"], "Título corregido")
        self.client.post(reverse("noticia_retirar", args=[self.noticia.pk]))
        self.assertEqual(self.client.get(reverse("noticia-list")).json(), [])


    def test_visitante_no_accede_al_panel(self):
        response = self.client.get(reverse("gestion_noticias"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/cuentas/login/", response.url)

    def test_imagen_solo_se_entrega_si_esta_publicada(self):
        with TemporaryDirectory() as directory, override_settings(MEDIA_ROOT=directory):
            self.noticia.imagen.save("prueba.jpg", ContentFile(b"imagen de prueba"))
            ruta = reverse("archivo_multimedia", kwargs={"ruta": self.noticia.imagen.name})
            self.assertEqual(self.client.get(ruta).status_code, 404)
            self.client.force_login(self.admin)
            self.client.post(reverse("noticia_publicar", args=[self.noticia.pk]))
            self.client.logout()
            response = self.client.get(ruta)
            self.assertEqual(response.status_code, 200)
            response.close()
            self.client.force_login(self.admin)
            self.client.post(reverse("noticia_retirar", args=[self.noticia.pk]))
            self.client.logout()
            self.assertEqual(self.client.get(ruta).status_code, 404)

    def test_carga_inicial_es_idempotente_y_crea_borradores(self):
        call_command("cargar_noticias_iniciales", verbosity=0)
        self.assertEqual(Noticia.objects.count(), 4)
        call_command("cargar_noticias_iniciales", verbosity=0)
        self.assertEqual(Noticia.objects.count(), 4)
        self.assertEqual(self.client.get(reverse("noticia-list")).json(), [])


class NoticiasPublicadasFixtureTests(TestCase):
    def test_importacion_muestra_las_tres_noticias_publicadas(self):
        call_command("loaddata", "noticias_publicadas", verbosity=0)

        self.assertEqual(Noticia.objects.filter(publicada=True).count(), 3)
        self.assertEqual(NoticiaPublicada.objects.count(), 3)
        response = self.client.get(reverse("noticia-list"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 3)
        titulos = {item["titulo"]["es"] for item in response.json()}
        self.assertTrue(any("Fiesta Navideña" in titulo for titulo in titulos))
        imagenes = [item["imagen"] for item in response.json() if item["imagen"]]
        self.assertEqual(len(imagenes), 3)
        for url in imagenes:
            imagen = self.client.get(urlsplit(url).path)
            self.assertEqual(imagen.status_code, 200)
            imagen.close()
