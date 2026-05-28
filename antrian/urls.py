from django.urls import path
from . import views

urlpatterns = [
    path('', views.monitor_view, name='monitor'),
    path('edit/<int:item_id>/', views.edit_view, name='edit_antrian'),
    path('selesai/<int:item_id>/', views.selesai_view, name='selesai_antrian'),
    path('reset/', views.reset_selesai_view, name='reset_antrian'),
    path('reset-nomor/', views.reset_nomor_view, name='reset_nomor'),
]