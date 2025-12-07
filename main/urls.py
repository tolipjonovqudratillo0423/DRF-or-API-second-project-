from django.urls import path
from .views import Qudratjon,Qudratillo,CorrectVersion
urlpatterns = [
    path('',CorrectVersion.MenuView),
    path('update/',Qudratillo.update,name="update")
]