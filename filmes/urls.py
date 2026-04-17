from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('listagem', views.tela_listagem, name='tela_listagem')
]
