# site_avaliacao/urls.py
from django.urls import path
from . import views  # importa views do próprio app

urlpatterns = [
    path('badenpowell/', views.index, name='index'),
    path("avaliacao/", views.avaliacao_view, name="avaliacao"),  # rota principal do app
]
