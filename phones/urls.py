from django.urls import path
from . import views

urlpatterns = [

    path('', views.telefon, name="telefon"),

    path('telefon/<int:pk>/', views.telefon_detail, name="telefon_detail"),

]