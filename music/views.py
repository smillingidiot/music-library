from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Album, Genre
from .forms import AlbumForm, ReviewForm


def home(request):
    query = request.GET.get('q')
    genre_id = request.GET.get('genre')

    albums = Album.objects.order_by('-created_at')
    genres = Genre.objects.all()

    if query:
        albums = albums.filter(title__icontains=query)

    if genre_id:
        albums = albums.filter(genre_id=genre_id)

    return render(request, 'music/home.html', {
        'albums': albums,
        'genres': genres,
        'query': query,
        'selected_genre': genre_id
    })


def album_detail(request, pk):
    album = get_object_or_404(Album, pk=pk)
    reviews = album.reviews.all().order_by('-created_at')

    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect('login')

        form = ReviewForm(request.POST)

        if form.is_valid():
            review = form.save(commit=False)
            review.album = album
            review.author = request.user
            review.save()
            return redirect('album_detail', pk=album.pk)
    else:
        form = ReviewForm()

    return render(request, 'music/album_detail.html', {
        'album': album,
        'reviews': reviews,
        'form': form
    })


@login_required
def album_create(request):
    if request.method == 'POST':
        form = AlbumForm(request.POST)

        if form.is_valid():
            album = form.save(commit=False)
            album.author = request.user
            album.save()
            return redirect('album_detail', pk=album.pk)
    else:
        form = AlbumForm()

    return render(request, 'music/album_form.html', {'form': form})
@login_required
def album_edit(request, pk):
    album = get_object_or_404(Album, pk=pk)

    if album.author != request.user:
        return redirect('album_detail', pk=album.pk)

    if request.method == 'POST':
        form = AlbumForm(request.POST, instance=album)

        if form.is_valid():
            form.save()
            return redirect('album_detail', pk=album.pk)
    else:
        form = AlbumForm(instance=album)

    return render(request, 'music/album_form.html', {
        'form': form,
        'title': 'Edit Album'
    })
@login_required
def album_delete(request, pk):
    album = get_object_or_404(Album, pk=pk)

    if album.author != request.user:
        return redirect('album_detail', pk=album.pk)

    if request.method == 'POST':
        album.delete()
        return redirect('home')

    return render(request, 'music/album_confirm_delete.html', {
        'album': album
    })