from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('packetgen', views.packetgen, name='packetgen'),
    path('settings', views.settings, name='settings'),
]