from django.urls import path
from farm import views

urlpattern=[
    path('', views.index,name="index"),
    path('about/', views.about,name="about"),
     path('contact/', views.contact,name="contact"),
    ]
