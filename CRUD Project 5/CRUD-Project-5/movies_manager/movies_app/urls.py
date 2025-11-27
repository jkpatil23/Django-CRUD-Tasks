from django.urls import path
from . import views

urlpatterns = [
    path('', views.movie_list, name='movie_list'),
    path('add/', views.movie_create, name='movie_create'),
    path('edit/<int:id>/', views.movie_edit, name='movie_edit'),
    path('delete/<int:id>/', views.movie_delete, name='movie_delete'),
]