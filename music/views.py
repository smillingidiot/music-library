from django.shortcuts import render, get_object_or_404
from .models import Album


def home(request):
    query = request.GET.get('q')

    albums = Album.objects.order_by('-created_at')

    if query:
        albums = albums.filter(title__icontains=query)

    return render(request, 'music/home.html', {
        'albums': albums,
        'query': query
    })


def album_detail(request, pk):
    album = get_object_or_404(Album, pk=pk)
    reviews = album.reviews.all().order_by('-created_at')

    return render(request, 'music/album_detail.html', {
        'album': album,
        'reviews': reviews
    })