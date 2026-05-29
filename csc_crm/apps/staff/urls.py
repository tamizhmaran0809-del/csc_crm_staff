from django.urls import path
from . import views

urlpatterns = [
    path('', views.overview, name='overview'),
    path('staff/edit/<int:id>/', views.staff_edit, name='staff_edit'),
    path('export/', views.staff_export, name='staff_export'),
]