from django.urls import path
from . import views

urlpatterns = [
    path('data/<int:ano>/<int:mes>/', views.data, name='data')
]