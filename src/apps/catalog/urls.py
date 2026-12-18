from django.urls import path

from .views import (
    CategoriaListAPIView,
    AtractivoListAPIView,
    AtractivoDetailAPIView,
)
from .views_noticias_api import NoticiaListAPIView

urlpatterns = [
    path('noticias/', NoticiaListAPIView.as_view(), name='noticia-list'),
    path(
        'categorias/',
        CategoriaListAPIView.as_view(),
        name='categoria-list'
    ),
    path(
        'atractivos/',
        AtractivoListAPIView.as_view(),
        name='atractivo-list'
    ),
    path(
        'atractivos/<slug:slug>/',
        AtractivoDetailAPIView.as_view(),
        name='atractivo-detail'
    ),
]
