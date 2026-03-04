from django.urls import path
from . import views

urlpatterns = [
    path('programmer-day/', views.programmer_day, name='programmer_day'),
]
