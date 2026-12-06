from django.urls import path
from . import views 

urlpatterns = [
	path('', views.du_index, name = "du_index"),
	path('o-mne/', views.o_mne, name = "o_mne"),
	path('vizitka/', views.du2_, name = "du2_"),
	path('teplota/', views.du3_teplota, name = "du3_teplota"),
]