from django.urls import path
from . import views

urlpatterns = [
    path('multiplication/', views.multiplication_table, name='multiplication_table'),
]
