from tempfile import TemporaryDirectory

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.exceptions import PermissionDenied, ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse

from apps.audit.models import EventoEditorial

from .models import (
    Categoria,
    Atractivo,
    VersionAtractivo,
    ImagenVersionAtractivo,
)

from .services import (
    crear_version,
    enviar_a_revision,
    observar_version,
    aprobar_version,
    eliminar_borrador,
    retirar_publicacion,
)


Usuario = get_user_model()


class FlujoEditorialTests(TestCase):

    @classmethod
    def setUpTestData(cls):

        call_command("configurar_roles", verbosity=0)

        cls.editor = Usuario.objects.create_user(
            username="editor_test",
            password="ClaveEditorial2026!",
            is_staff=False,
        )

        cls.editor.groups.add(
            Group.objects.get(
                name="Editores de contenido"
            )
        )

        cls.administrador = Usuario.objects.create_user(
            username="admin_test",
            password="ClaveAdministrativa2026!",
            is_staff=True,
        )

        cls.administrador.groups.add(
            Group.objects.get(
                name="Administradores"
            )
        )

        cls.categoria = Categoria.objects.create(
            nombre="Patrimonio",
            activa=True,
        )

        cls.atractivo = Atractivo.objects.create(
            nombre="Museo de Casablanca",
            descripcion="Descripción original",
            categoria=cls.categoria,
            publicado=True,
        )

        cls.version_inicial = VersionAtractivo.objects.create(
            atractivo=cls.atractivo,
            numero_version=1,
            nombre=cls.atractivo.nombre,
            descripcion=cls.atractivo.descripcion,
            categoria=cls.categoria,
            zona=cls.atractivo.zona,
            estado=VersionAtractivo.Estado.APROBADA,
            importada=True,
        )

        cls.atractivo.version_publicada = cls.version_inicial

        cls.atractivo.save()


    # ==============================================
    # CREACIÓN DE VERSIONES
    # ==============================================

    def test_editor_puede_crear_version(self):

        version = crear_version(
            self.atractivo.pk,
            self.editor,
        )

        self.assertEqual(
            version.numero_version,
            2,
        )

        self.assertEqual(
            version.estado,
            VersionAtractivo.Estado.BORRADOR,
        )


    def test_no_duplica_borradores(self):

        primera = crear_version(
            self.atractivo.pk,
            self.editor,
        )

        segunda = crear_version(
            self.atractivo.pk,
            self.editor,
        )

        self.assertEqual(
            primera.pk,
            segunda.pk,
        )


    # ==============================================
    # CONSERVACIÓN DEL CONTENIDO PÚBLICO
    # ==============================================

    def test_borrador_no_modifica_publicacion(self):

        version = crear_version(
            self.atractivo.pk,
            self.editor,
        )

        version.descripcion = "Descripción modificada"

        version.save()

        self.atractivo.refresh_from_db()

        self.assertEqual(
            self.atractivo.descripcion,
            "Descripción original",
        )

        self.assertEqual(
            self.atractivo.version_publicada_id,
            self.version_inicial.pk,
        )

        respuesta = self.client.get(
            reverse(
                "atractivo-detail",
                kwargs={"slug": self.atractivo.slug},
            )
        )

        self.assertEqual(
            respuesta.status_code,
            200,
        )

        self.assertEqual(
            respuesta.json()["descripcion"],
            "Descripción original",
        )


    # ==============================================
    # ENVÍO Y REVISIÓN
    # ==============================================

    def test_editor_puede_enviar_a_revision(self):

        version = crear_version(
            self.atractivo.pk,
            self.editor,
        )

        enviar_a_revision(
            version.pk,
            self.editor,
        )

        version.refresh_from_db()

        self.assertEqual(
            version.estado,
            VersionAtractivo.Estado.PENDIENTE,
        )

        self.assertFalse(version.es_editable)


    def test_editor_no_puede_aprobar(self):

        version = crear_version(
            self.atractivo.pk,
            self.editor,
        )

        enviar_a_revision(
            version.pk,
            self.editor,
        )

        with self.assertRaises(PermissionDenied):

            aprobar_version(
                version.pk,
                self.editor,
            )


    def test_administrador_puede_observar(self):

        version = crear_version(
            self.atractivo.pk,
            self.editor,
        )

        enviar_a_revision(
            version.pk,
            self.editor,
        )

        observar_version(
            version.pk,
            self.administrador,
            "Ampliar descripción",
        )

        version.refresh_from_db()

        self.assertEqual(
            version.estado,
            VersionAtractivo.Estado.OBSERVADA,
        )

        self.assertTrue(version.es_editable)

        self.assertEqual(
            version.observaciones,
            "Ampliar descripción",
        )


    def test_editor_puede_corregir_y_reenviar(self):

        version = crear_version(
            self.atractivo.pk,
            self.editor,
        )

        enviar_a_revision(
            version.pk,
            self.editor,
        )

        observar_version(
            version.pk,
            self.administrador,
            "Corregir contenido",
        )

        version.refresh_from_db()

        version.descripcion = "Contenido corregido"

        version.save()

        enviar_a_revision(
            version.pk,
            self.editor,
        )

        version.refresh_from_db()

        self.assertEqual(
            version.estado,
            VersionAtractivo.Estado.PENDIENTE,
        )


    # ==============================================
    # APROBACIÓN Y PUBLICACIÓN
    # ==============================================

    def test_administrador_puede_publicar(self):

        version = crear_version(
            self.atractivo.pk,
            self.editor,
        )

        version.descripcion = "Contenido actualizado"

        version.save()

        enviar_a_revision(
            version.pk,
            self.editor,
        )

        aprobar_version(
            version.pk,
            self.administrador,
        )

        version.refresh_from_db()

        self.atractivo.refresh_from_db()

        self.assertEqual(
            version.estado,
            VersionAtractivo.Estado.APROBADA,
        )

        self.assertEqual(
            self.atractivo.version_publicada_id,
            version.pk,
        )

        self.assertEqual(
            self.atractivo.descripcion,
            "Contenido actualizado",
        )

        respuesta = self.client.get(
            reverse(
                "atractivo-detail",
                kwargs={"slug": self.atractivo.slug},
            )
        )

        self.assertEqual(
            respuesta.json()["descripcion"],
            "Contenido actualizado",
        )


    def test_administrador_puede_aprobar_su_propia_version(self):

        version = crear_version(
            self.atractivo.pk,
            self.administrador,
        )

        enviar_a_revision(
            version.pk,
            self.administrador,
        )

        aprobar_version(
            version.pk,
            self.administrador,
        )

        version.refresh_from_db()

        self.assertEqual(
            version.estado,
            VersionAtractivo.Estado.APROBADA,
        )

        self.atractivo.refresh_from_db()

        self.assertTrue(self.atractivo.publicado)

    def test_administrador_puede_publicar_directamente_sin_revision(self):

        version = crear_version(
            self.atractivo.pk,
            self.administrador,
        )

        # Sin enviar a revisión: el administrador publica su borrador.
        aprobar_version(
            version.pk,
            self.administrador,
        )

        version.refresh_from_db()

        self.assertEqual(
            version.estado,
            VersionAtractivo.Estado.APROBADA,
        )

        self.atractivo.refresh_from_db()

        self.assertEqual(
            self.atractivo.version_publicada_id,
            version.pk,
        )

        self.assertTrue(self.atractivo.publicado)


    def test_conserva_version_anterior(self):

        version = crear_version(
            self.atractivo.pk,
            self.editor,
        )

        enviar_a_revision(
            version.pk,
            self.editor,
        )

        aprobar_version(
            version.pk,
            self.administrador,
        )

        self.assertTrue(
            VersionAtractivo.objects.filter(
                pk=self.version_inicial.pk,
                estado=VersionAtractivo.Estado.APROBADA,
            ).exists()
        )

        self.assertEqual(
            self.atractivo.versiones.count(),
            2,
        )


    def test_administrador_puede_retirar_publicacion(self):

        retirar_publicacion(
            self.atractivo.pk,
            self.administrador,
        )

        self.atractivo.refresh_from_db()

        self.assertFalse(
            self.atractivo.publicado
        )

        respuesta = self.client.get(
            reverse(
                "atractivo-detail",
                kwargs={"slug": self.atractivo.slug},
            )
        )

        self.assertEqual(
            respuesta.status_code,
            404,
        )


    # ==============================================
    # SEGURIDAD DEL PANEL
    # ==============================================

    def test_editor_no_accede_a_usuarios(self):

        self.client.force_login(self.editor)

        respuesta = self.client.get(
            reverse("gestion_usuarios")
        )

        self.assertEqual(
            respuesta.status_code,
            403,
        )


    def test_editor_no_aprueba_mediante_post(self):

        version = crear_version(
            self.atractivo.pk,
            self.editor,
        )

        enviar_a_revision(
            version.pk,
            self.editor,
        )

        self.client.force_login(self.editor)

        respuesta = self.client.post(
            reverse(
                "version_aprobar",
                kwargs={"version_id": version.pk},
            )
        )

        self.assertEqual(
            respuesta.status_code,
            403,
        )


    def test_version_pendiente_no_se_edita(self):

        version = crear_version(
            self.atractivo.pk,
            self.editor,
        )

        enviar_a_revision(
            version.pk,
            self.editor,
        )

        self.client.force_login(self.editor)

        respuesta = self.client.post(
            reverse(
                "version_editar",
                kwargs={"version_id": version.pk},
            ),
            {
                "descripcion": "Cambio no autorizado",
            },
        )

        self.assertEqual(
            respuesta.status_code,
            302,
        )

        version.refresh_from_db()

        self.assertEqual(
            version.descripcion,
            "Descripción original",
        )


    def test_admin_no_modifica_catalogo_directamente(self):

        self.client.force_login(
            self.administrador
        )

        respuesta = self.client.post(
            reverse(
                "admin:catalog_atractivo_change",
                args=[self.atractivo.pk],
            ),
            {
                "nombre": "Cambio directo",
            },
        )

        self.assertEqual(
            respuesta.status_code,
            403,
        )

        self.atractivo.refresh_from_db()

        self.assertEqual(
            self.atractivo.nombre,
            "Museo de Casablanca",
        )


    # ==============================================
    # AUDITORÍA
    # ==============================================

    def test_registra_eventos_editoriales(self):

        version = crear_version(
            self.atractivo.pk,
            self.editor,
        )

        enviar_a_revision(
            version.pk,
            self.editor,
        )

        aprobar_version(
            version.pk,
            self.administrador,
        )

        acciones = list(
            EventoEditorial.objects.filter(
                version=version
            ).values_list(
                "accion",
                flat=True,
            )
        )

        self.assertIn("creacion", acciones)

        self.assertIn("envio", acciones)

        self.assertIn("aprobacion", acciones)


    # ==============================================
    # PROTECCIÓN MULTIMEDIA
    # ==============================================

    def test_imagen_borrador_no_es_publica(self):

        with TemporaryDirectory() as directorio:

            with override_settings(
                MEDIA_ROOT=directorio
            ):

                version = crear_version(
                    self.atractivo.pk,
                    self.editor,
                )

                imagen = ImagenVersionAtractivo.objects.create(
                    version=version,
                    imagen=SimpleUploadedFile(
                        "prueba.png",
                        b"contenido-de-prueba",
                        content_type="image/png",
                    ),
                )

                respuesta = self.client.get(
                    imagen.imagen.url
                )

                self.assertEqual(
                    respuesta.status_code,
                    404,
                )

                self.client.force_login(self.editor)

                respuesta = self.client.get(
                    imagen.imagen.url
                )

                self.assertEqual(
                    respuesta.status_code,
                    200,
                )

                respuesta.close()

class EliminarBorradorTests(TestCase):

    @classmethod
    def setUpTestData(cls):

        call_command("configurar_roles", verbosity=0)

        cls.editor = Usuario.objects.create_user(
            username="editor_borrador",
            password="ClaveEditorial2026!",
            is_staff=False,
        )

        cls.editor.groups.add(
            Group.objects.get(
                name="Editores de contenido"
            )
        )

        cls.administrador = Usuario.objects.create_user(
            username="admin_borrador",
            password="ClaveAdministrativa2026!",
            is_staff=True,
        )

        cls.administrador.groups.add(
            Group.objects.get(
                name="Administradores"
            )
        )

        cls.categoria = Categoria.objects.create(
            nombre="Costumbres",
            activa=True,
        )

        cls.atractivo = Atractivo.objects.create(
            nombre="Fiesta de Cuasimodo",
            descripcion="Descripción original",
            categoria=cls.categoria,
            publicado=True,
        )

        cls.version_inicial = VersionAtractivo.objects.create(
            atractivo=cls.atractivo,
            numero_version=1,
            nombre=cls.atractivo.nombre,
            descripcion=cls.atractivo.descripcion,
            categoria=cls.categoria,
            zona=cls.atractivo.zona,
            estado=VersionAtractivo.Estado.APROBADA,
            importada=True,
        )

        cls.atractivo.version_publicada = cls.version_inicial

        cls.atractivo.save()


    def test_administrador_elimina_borrador(self):

        version = crear_version(
            self.atractivo.pk,
            self.editor,
        )

        eliminar_borrador(
            version.pk,
            self.administrador,
        )

        self.assertFalse(
            VersionAtractivo.objects.filter(
                pk=version.pk
            ).exists()
        )

        self.assertTrue(
            EventoEditorial.objects.filter(
                atractivo=self.atractivo,
                version__isnull=True,
                accion=EventoEditorial.Accion.ELIMINACION,
            ).exists()
        )


    def test_editor_no_puede_eliminar_borrador(self):

        version = crear_version(
            self.atractivo.pk,
            self.editor,
        )

        with self.assertRaises(PermissionDenied):

            eliminar_borrador(
                version.pk,
                self.editor,
            )

        self.assertTrue(
            VersionAtractivo.objects.filter(
                pk=version.pk
            ).exists()
        )


    def test_no_elimina_version_pendiente(self):

        version = crear_version(
            self.atractivo.pk,
            self.editor,
        )

        enviar_a_revision(
            version.pk,
            self.editor,
        )

        with self.assertRaises(ValidationError):

            eliminar_borrador(
                version.pk,
                self.administrador,
            )

        self.assertTrue(
            VersionAtractivo.objects.filter(
                pk=version.pk
            ).exists()
        )


    def test_no_elimina_version_publicada(self):

        with self.assertRaises(ValidationError):

            eliminar_borrador(
                self.version_inicial.pk,
                self.administrador,
            )

        self.assertTrue(
            VersionAtractivo.objects.filter(
                pk=self.version_inicial.pk
            ).exists()
        )


    def test_editor_no_accede_por_post(self):

        version = crear_version(
            self.atractivo.pk,
            self.editor,
        )

        self.client.force_login(self.editor)

        respuesta = self.client.post(
            reverse(
                "version_eliminar",
                kwargs={"version_id": version.pk},
            )
        )

        self.assertEqual(
            respuesta.status_code,
            403,
        )

        self.assertTrue(
            VersionAtractivo.objects.filter(
                pk=version.pk
            ).exists()
        )


    def test_boton_eliminar_borrador_ya_no_se_muestra(self):

        version = crear_version(
            self.atractivo.pk,
            self.editor,
        )

        for usuario in (
            self.editor,
            self.administrador,
        ):

            self.client.force_login(usuario)

            respuesta = self.client.get(
                reverse(
                    "version_detalle",
                    kwargs={"version_id": version.pk},
                )
            )

            self.assertNotContains(
                respuesta,
                "Eliminar borrador",
            )


    def test_administrador_elimina_por_post(self):

        version = crear_version(
            self.atractivo.pk,
            self.editor,
        )

        self.client.force_login(
            self.administrador
        )

        respuesta = self.client.post(
            reverse(
                "version_eliminar",
                kwargs={"version_id": version.pk},
            )
        )

        self.assertRedirects(
            respuesta,
            reverse(
                "atractivo_editar",
                kwargs={"pk": self.atractivo.pk},
            ),
        )

        self.assertFalse(
            VersionAtractivo.objects.filter(
                pk=version.pk
            ).exists()
        )


class EliminarAtractivoTests(TestCase):

    @classmethod
    def setUpTestData(cls):

        call_command("configurar_roles", verbosity=0)

        cls.editor = Usuario.objects.create_user(
            username="editor_ficha",
            password="ClaveEditorial2026!",
            is_staff=False,
        )

        cls.editor.groups.add(
            Group.objects.get(
                name="Editores de contenido"
            )
        )

        cls.administrador = Usuario.objects.create_user(
            username="admin_ficha",
            password="ClaveAdministrativa2026!",
            is_staff=True,
        )

        cls.administrador.groups.add(
            Group.objects.get(
                name="Administradores"
            )
        )

        cls.categoria = Categoria.objects.create(
            nombre="Tradiciones",
            activa=True,
        )

        cls.borrador = Atractivo.objects.create(
            nombre="Ficha solo borrador",
            descripcion="Nunca publicada",
            categoria=cls.categoria,
            publicado=False,
        )

        VersionAtractivo.objects.create(
            atractivo=cls.borrador,
            numero_version=1,
            nombre=cls.borrador.nombre,
            descripcion=cls.borrador.descripcion,
            categoria=cls.categoria,
            zona=cls.borrador.zona,
            estado=VersionAtractivo.Estado.BORRADOR,
            creado_por=cls.editor,
        )

        cls.publicado = Atractivo.objects.create(
            nombre="Ficha publicada",
            descripcion="Visible en el sitio",
            categoria=cls.categoria,
            publicado=True,
        )

        cls.version_publicada = VersionAtractivo.objects.create(
            atractivo=cls.publicado,
            numero_version=1,
            nombre=cls.publicado.nombre,
            descripcion=cls.publicado.descripcion,
            categoria=cls.categoria,
            zona=cls.publicado.zona,
            estado=VersionAtractivo.Estado.APROBADA,
            importada=True,
        )

        cls.publicado.version_publicada = cls.version_publicada

        cls.publicado.save()

        cls.retirado = Atractivo.objects.create(
            nombre="Ficha retirada",
            descripcion="Publicada y luego retirada",
            categoria=cls.categoria,
            publicado=False,
        )

        cls.version_retirada = VersionAtractivo.objects.create(
            atractivo=cls.retirado,
            numero_version=1,
            nombre=cls.retirado.nombre,
            descripcion=cls.retirado.descripcion,
            categoria=cls.categoria,
            zona=cls.retirado.zona,
            estado=VersionAtractivo.Estado.APROBADA,
            importada=True,
        )

        cls.retirado.version_publicada = cls.version_retirada

        cls.retirado.save()


    def test_administrador_elimina_ficha_sin_publicar(self):

        self.client.force_login(
            self.administrador
        )

        respuesta = self.client.post(
            reverse(
                "atractivo_eliminar",
                kwargs={"pk": self.borrador.pk},
            )
        )

        self.assertRedirects(
            respuesta,
            reverse("gestion_atractivos"),
        )

        self.assertFalse(
            Atractivo.objects.filter(
                pk=self.borrador.pk
            ).exists()
        )

        self.assertFalse(
            VersionAtractivo.objects.filter(
                atractivo_id=self.borrador.pk
            ).exists()
        )


    def test_editor_no_elimina_ficha(self):

        self.client.force_login(self.editor)

        respuesta = self.client.post(
            reverse(
                "atractivo_eliminar",
                kwargs={"pk": self.borrador.pk},
            )
        )

        self.assertEqual(
            respuesta.status_code,
            403,
        )

        self.assertTrue(
            Atractivo.objects.filter(
                pk=self.borrador.pk
            ).exists()
        )


    def test_no_elimina_ficha_publicada(self):

        self.client.force_login(
            self.administrador
        )

        respuesta = self.client.post(
            reverse(
                "atractivo_eliminar",
                kwargs={"pk": self.publicado.pk},
            )
        )

        self.assertRedirects(
            respuesta,
            reverse(
                "atractivo_editar",
                kwargs={"pk": self.publicado.pk},
            ),
        )

        self.assertTrue(
            Atractivo.objects.filter(
                pk=self.publicado.pk
            ).exists()
        )


    def test_administrador_elimina_ficha_retirada(self):

        self.client.force_login(
            self.administrador
        )

        respuesta = self.client.post(
            reverse(
                "atractivo_eliminar",
                kwargs={"pk": self.retirado.pk},
            )
        )

        self.assertRedirects(
            respuesta,
            reverse("gestion_atractivos"),
        )

        self.assertFalse(
            Atractivo.objects.filter(
                pk=self.retirado.pk
            ).exists()
        )


    def test_botones_solo_para_administrador_y_fichas_sin_publicar(self):

        url_borrador = reverse(
            "atractivo_eliminar",
            kwargs={"pk": self.borrador.pk},
        )

        url_publicado = reverse(
            "atractivo_eliminar",
            kwargs={"pk": self.publicado.pk},
        )

        url_retirado = reverse(
            "atractivo_eliminar",
            kwargs={"pk": self.retirado.pk},
        )

        self.client.force_login(self.editor)

        respuesta = self.client.get(
            reverse("gestion_atractivos")
        )

        self.assertNotContains(respuesta, url_borrador)

        self.assertNotContains(respuesta, url_retirado)

        self.client.force_login(
            self.administrador
        )

        respuesta = self.client.get(
            reverse("gestion_atractivos")
        )

        self.assertContains(respuesta, url_borrador)

        self.assertContains(respuesta, url_retirado)

        self.assertNotContains(respuesta, url_publicado)


    def test_resumen_no_lista_fichas_no_publicadas(self):

        url_borrador = reverse(
            "atractivo_eliminar",
            kwargs={"pk": self.borrador.pk},
        )

        self.client.force_login(
            self.administrador
        )

        respuesta = self.client.get(
            reverse("gestion_dashboard")
        )

        self.assertNotContains(
            respuesta,
            self.borrador.nombre,
        )

        self.assertNotContains(respuesta, url_borrador)

        self.assertContains(
            respuesta,
            "No publicados",
        )


class ListadoAtractivosTests(TestCase):

    @classmethod
    def setUpTestData(cls):

        call_command("configurar_roles", verbosity=0)

        cls.editor = Usuario.objects.create_user(
            username="editor_listado",
            password="ClaveEditorial2026!",
            is_staff=False,
        )

        cls.editor.groups.add(
            Group.objects.get(
                name="Editores de contenido"
            )
        )

        cls.categoria = Categoria.objects.create(
            nombre="Paisajes",
            activa=True,
        )

        cls.publicado_alfa = Atractivo.objects.create(
            nombre="Alfa Publicado",
            descripcion="Ficha publicada en Casablanca",
            categoria=cls.categoria,
            zona=Atractivo.Zona.CASABLANCA,
            publicado=True,
        )

        cls.publicado_zeta = Atractivo.objects.create(
            nombre="Zeta Publicado",
            descripcion="Ficha publicada en Quintay",
            categoria=cls.categoria,
            zona=Atractivo.Zona.QUINTAY,
            publicado=True,
        )

        cls.borrador_beta = Atractivo.objects.create(
            nombre="Beta Borrador",
            descripcion="Ficha no publicada en Quintay",
            categoria=cls.categoria,
            zona=Atractivo.Zona.QUINTAY,
            publicado=False,
        )

        cls.borrador_omega = Atractivo.objects.create(
            nombre="Omega Borrador",
            descripcion="Ficha no publicada en Casablanca",
            categoria=cls.categoria,
            zona=Atractivo.Zona.CASABLANCA,
            publicado=False,
        )


    def test_separa_publicados_y_no_publicados(self):

        self.client.force_login(self.editor)

        respuesta = self.client.get(
            reverse("gestion_atractivos")
        )

        publicados = list(
            respuesta.context["publicados"]
        )

        no_publicados = list(
            respuesta.context["no_publicados"]
        )

        self.assertEqual(
            [a.pk for a in publicados],
            [
                self.publicado_alfa.pk,
                self.publicado_zeta.pk,
            ],
        )

        self.assertEqual(
            [a.pk for a in no_publicados],
            [
                self.borrador_beta.pk,
                self.borrador_omega.pk,
            ],
        )


    def test_ordena_por_nombre_descendente(self):

        self.client.force_login(self.editor)

        respuesta = self.client.get(
            reverse("gestion_atractivos"),
            {"orden": "nombre_desc"},
        )

        self.assertEqual(
            [
                a.nombre
                for a in respuesta.context["publicados"]
            ],
            [
                "Zeta Publicado",
                "Alfa Publicado",
            ],
        )


    def test_ordena_por_lugar(self):

        self.client.force_login(self.editor)

        respuesta = self.client.get(
            reverse("gestion_atractivos"),
            {"orden": "zona"},
        )

        self.assertEqual(
            [
                a.nombre
                for a in respuesta.context["publicados"]
            ],
            [
                "Alfa Publicado",
                "Zeta Publicado",
            ],
        )

        self.assertEqual(
            [
                a.nombre
                for a in respuesta.context["no_publicados"]
            ],
            [
                "Omega Borrador",
                "Beta Borrador",
            ],
        )


    def test_muestra_las_dos_listas_con_sus_colores(self):

        self.client.force_login(self.editor)

        respuesta = self.client.get(
            reverse("gestion_atractivos")
        )

        self.assertContains(
            respuesta,
            "g-list-block--publicados",
        )

        self.assertContains(
            respuesta,
            "g-list-block--no-publicados",
        )

        self.assertContains(respuesta, "Publicados")

        self.assertContains(respuesta, "No publicados")


    def test_filtra_por_busqueda(self):

        self.client.force_login(self.editor)

        respuesta = self.client.get(
            reverse("gestion_atractivos"),
            {"q": "Alfa"},
        )

        self.assertEqual(
            [
                a.nombre
                for a in respuesta.context["publicados"]
            ],
            ["Alfa Publicado"],
        )

        self.assertEqual(
            list(respuesta.context["no_publicados"]),
            [],
        )

        self.assertEqual(
            respuesta.context["cantidad"],
            1,
        )


    def test_filtra_por_zona(self):

        self.client.force_login(self.editor)

        respuesta = self.client.get(
            reverse("gestion_atractivos"),
            {"zona": "quintay"},
        )

        self.assertEqual(
            [
                a.nombre
                for a in respuesta.context["publicados"]
            ],
            ["Zeta Publicado"],
        )

        self.assertEqual(
            [
                a.nombre
                for a in respuesta.context["no_publicados"]
            ],
            ["Beta Borrador"],
        )

        self.assertEqual(
            respuesta.context["cantidad"],
            2,
        )


    def test_filtra_y_ordena_a_la_vez(self):

        self.client.force_login(self.editor)

        respuesta = self.client.get(
            reverse("gestion_atractivos"),
            {
                "zona": "quintay",
                "orden": "nombre_desc",
            },
        )

        self.assertEqual(
            [
                a.nombre
                for a in respuesta.context["publicados"]
            ],
            ["Zeta Publicado"],
        )

        self.assertEqual(
            [
                a.nombre
                for a in respuesta.context["no_publicados"]
            ],
            ["Beta Borrador"],
        )

        self.assertEqual(
            respuesta.context["zona"],
            "quintay",
        )

        self.assertEqual(
            respuesta.context["orden"],
            "nombre_desc",
        )


    def test_busqueda_ignora_tildes_y_mayusculas(self):

        Atractivo.objects.create(
            nombre="Santuario Purísima Virgen de Lo Vásquez",
            descripcion="Ficha con tildes",
            categoria=self.categoria,
            zona=Atractivo.Zona.CASABLANCA,
            publicado=True,
        )

        self.client.force_login(self.editor)

        for termino in (
            "Vasquez",
            "VÁSQUEZ",
            "Purisima",
            "purísima",
        ):

            respuesta = self.client.get(
                reverse("gestion_atractivos"),
                {"q": termino},
            )

            self.assertEqual(
                respuesta.context["cantidad"],
                1,
            )

            self.assertEqual(
                [
                    a.nombre
                    for a in respuesta.context["publicados"]
                ],
                [
                    "Santuario Purísima Virgen de Lo Vásquez"
                ],
            )


class DetallePublicoAtractivoTests(TestCase):

    @classmethod
    def setUpTestData(cls):

        cls.categoria = Categoria.objects.create(
            nombre="Patrimonio público",
            activa=True,
        )

        cls.categoria_inactiva = Categoria.objects.create(
            nombre="Categoría oculta",
            activa=False,
        )

        cls.publicado = Atractivo.objects.create(
            nombre="Atractivo Publicado",
            descripcion="Descripción pública del atractivo.",
            categoria=cls.categoria,
            zona=Atractivo.Zona.CASABLANCA,
            direccion="Av. Constitución 123",
            publicado=True,
        )

        cls.no_publicado = Atractivo.objects.create(
            nombre="Atractivo Oculto",
            descripcion="No debería mostrarse.",
            categoria=cls.categoria,
            publicado=False,
        )

        cls.categoria_oculta = Atractivo.objects.create(
            nombre="Atractivo de Categoría Inactiva",
            descripcion="No debería mostrarse.",
            categoria=cls.categoria_inactiva,
            publicado=True,
        )

    def test_detalle_publicado_usa_plantilla_publica(self):

        respuesta = self.client.get(
            self.publicado.get_absolute_url()
        )

        self.assertEqual(respuesta.status_code, 200)

        self.assertTemplateUsed(
            respuesta,
            "atractivo_detalle.html",
        )

        self.assertContains(
            respuesta,
            "css/atractivos.css",
        )

        self.assertContains(
            respuesta,
            "attraction-profile",
        )

        self.assertContains(
            respuesta,
            self.publicado.nombre,
        )

        self.assertContains(
            respuesta,
            self.publicado.descripcion,
        )

        self.assertContains(
            respuesta,
            "Cómo llegar",
        )

    def test_detalle_no_publicado_devuelve_404(self):

        respuesta = self.client.get(
            self.no_publicado.get_absolute_url()
        )

        self.assertEqual(respuesta.status_code, 404)

    def test_detalle_con_categoria_inactiva_devuelve_404(self):

        respuesta = self.client.get(
            self.categoria_oculta.get_absolute_url()
        )

        self.assertEqual(respuesta.status_code, 404)
