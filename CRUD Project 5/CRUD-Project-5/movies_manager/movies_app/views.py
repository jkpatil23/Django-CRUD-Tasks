from django.shortcuts import render, redirect, get_object_or_404
from .models import Movie
from .forms import MovieForm

def movie_list(request):
    query = request.GET.get("q")
    if query:
        movies = Movie.objects.filter(name__icontains=query)
    else:
        movies = Movie.objects.all()

    return render(request, "movies_app/movie_list.html", {"movies": movies})

def movie_create(request):
    if request.method == "POST":
        form = MovieForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("movie_list")
    else:
        form = MovieForm()

    return render(request, "movies_app/movie_form.html", {"form": form})

def movie_edit(request, id):
    movie = get_object_or_404(Movie, id=id)
    if request.method == "POST":
        form = MovieForm(request.POST, request.FILES, instance=movie)
        if form.is_valid():
            form.save()
            return redirect("movie_list")
    else:
        form = MovieForm(instance=movie)

    return render(request, "movies_app/movie_form.html", {"form": form})

def movie_delete(request, id):
    movie = get_object_or_404(Movie, id=id)
    if request.method == "POST":
        movie.delete()
        return redirect("movie_list")

    return render(request, "movies_app/movie_confirm_delete.html", {"movie": movie})