from django.shortcuts import render
from .models import Album


def home(request):
    albums = Album.objects.order_by('-created_at')

    return render(request, 'music/home.html', {
        'albums': albums
    })