from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django import forms
from django.views.decorators.http import require_POST

from .models import Noticia, NoticiaPublicada
from .permissions import es_administrador, es_funcionario
from .views_gestion import requiere_permiso


class NoticiaForm(forms.ModelForm):
    class Meta:
        model = Noticia
        fields = ("titulo", "resumen", "contenido", "categoria", "imagen", "fuente_url")
        widgets = {"contenido": forms.Textarea(attrs={"rows": 10})}


@requiere_permiso(es_funcionario)
def gestion_noticias(request):
    return render(request, "gestion/noticia_list.html", {
        "noticias": Noticia.objects.all(),
        "es_administrador": es_administrador(request.user),
    })


@requiere_permiso(es_funcionario)
def noticia_crear(request):
    form = NoticiaForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        noticia = form.save()
        messages.success(request, "Noticia guardada como borrador.")
        return redirect("noticia_editar", pk=noticia.pk)
    return render(request, "gestion/noticia_form.html", {"form": form})


@requiere_permiso(es_funcionario)
def noticia_editar(request, pk):
    noticia = get_object_or_404(Noticia, pk=pk)
    form = NoticiaForm(request.POST or None, request.FILES or None, instance=noticia)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Cambios guardados. La versión pública no cambia hasta publicar.")
        return redirect("noticia_editar", pk=pk)
    return render(request, "gestion/noticia_form.html", {
        "form": form,
        "noticia": noticia,
        "es_administrador": es_administrador(request.user),
    })


@require_POST
@requiere_permiso(es_administrador)
def noticia_publicar(request, pk):
    with transaction.atomic():
        noticia = get_object_or_404(Noticia.objects.select_for_update(), pk=pk)
        NoticiaPublicada.objects.update_or_create(
            noticia=noticia,
            defaults={
                "titulo": noticia.titulo,
                "resumen": noticia.resumen,
                "contenido": noticia.contenido,
                "categoria": noticia.categoria,
                "imagen": noticia.imagen.name if noticia.imagen else "",
                "fuente_url": noticia.fuente_url,
            },
        )
        noticia.publicada = True
        noticia.fecha_publicacion = timezone.now()
        noticia.save(update_fields=["publicada", "fecha_publicacion", "fecha_actualizacion"])
    messages.success(request, "Noticia publicada en el portal.")
    return redirect("gestion_noticias")


@require_POST
@requiere_permiso(es_administrador)
def noticia_retirar(request, pk):
    noticia = get_object_or_404(Noticia, pk=pk)
    noticia.publicada = False
    noticia.save(update_fields=["publicada", "fecha_actualizacion"])
    messages.success(request, "Noticia retirada del portal.")
    return redirect("gestion_noticias")
