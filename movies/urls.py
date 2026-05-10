from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    path('search/',views.search_movie,name='search'),
    path('movies/',views.movie_list,name='movie_list'),
    path('movie_view/<int:id>/',views.show_movie,name='show_movie')
    ]