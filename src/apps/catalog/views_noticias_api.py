from django.utils import timezone
from rest_framework import generics, serializers
from rest_framework.permissions import AllowAny

from .models import NoticiaPublicada


class NoticiaPublicaSerializer(serializers.ModelSerializer):
    titulo = serializers.SerializerMethodField()
    resumen = serializers.SerializerMethodField()
    contenido = serializers.SerializerMethodField()
    imagen = serializers.SerializerMethodField()
    categoria = serializers.CharField()
    fecha = serializers.SerializerMethodField()

    class Meta:
        model = NoticiaPublicada
        fields = ("id", "titulo", "resumen", "contenido", "categoria", "imagen", "fecha", "fuente_url")

    def get_titulo(self, obj):
        return {"es": obj.titulo}

    def get_resumen(self, obj):
        return {"es": obj.resumen}

    def get_contenido(self, obj):
        return {"es": [p.strip() for p in obj.contenido.split("\n\n") if p.strip()]}

    def get_imagen(self, obj):
        if not obj.imagen:
            return ""
        from django.core.files.storage import default_storage
        return self.context["request"].build_absolute_uri(default_storage.url(obj.imagen))

    def get_fecha(self, obj):
        return timezone.localdate(obj.noticia.fecha_publicacion).isoformat()


class NoticiaListAPIView(generics.ListAPIView):
    serializer_class = NoticiaPublicaSerializer
    permission_classes = [AllowAny]
    pagination_class = None

    def get_queryset(self):
        return (NoticiaPublicada.objects.filter(noticia__publicada=True)
                .select_related("noticia")
                .order_by("-noticia__fecha_publicacion", "-pk"))
