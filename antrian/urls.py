from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('ambil/<int:pk>/', views.ambil_barang, name='ambil_barang'),
    path('hapus/<int:pk>/', views.hapus_riwayat, name='hapus_riwayat'),
    path('edit/<int:pk>/', views.edit_antrian, name='edit_antrian'),
]