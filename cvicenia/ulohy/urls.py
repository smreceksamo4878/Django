from django.urls import path
from . import views 

urlpatterns = [
    path('', views.index, name = "index"),
	path('ahoj/', views.ahoj, name = "ahoj"),
    path('rozvrh/', views.rozvrh, name = "rozvrh"),
    path('pozdrav/', views.pozdrav, name = "pozdrav"),
    path('sucet/', views.sucet, name = "sucet"),
    path('kalkulacka/', views.kalkulacka, name = "kalkulacka"),
    path('obdlznik/', views.obdlznik, name = "obdlznik"),
    path('bmi/', views.bmi, name = "bmi"),
]