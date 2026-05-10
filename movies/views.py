from django.shortcuts import render,redirect,get_object_or_404
from .models import Movies
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator

@login_required
def search_movie(request):
    query = request.GET.get("movie")

    movies = Movies.objects.none()   # 👈 safe default

    if query:
        movies = Movies.objects.filter(
            Q(name__icontains=query) |
            Q(gener__icontains=query) |
            Q(description__icontains=query)
        )

    paginator = Paginator(movies, 15)
    page_num = request.GET.get('page')
    page_obj = paginator.get_page(page_num)

    return render(request, 'search.html', {
        'query': query,
        'page_obj': page_obj
    })

@login_required
def movie_list(request):
    movies = Movies.objects.all()

    paginator = Paginator(movies, 10)
    page_num = request.GET.get('page')
    page_obj = paginator.get_page(page_num)

    return render(request, 'movies.html', {
        'page_obj': page_obj
    })

@login_required
def show_movie(request,id):
    movie=get_object_or_404(Movies,id=id)
    return render(request,'movie_view.html',{'movie':movie})




