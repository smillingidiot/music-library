from django.contrib import admin
from .models import Genre, Album, Review


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name',)


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ('title', 'artist', 'genre', 'release_year', 'author', 'created_at')
    search_fields = ('title', 'artist')
    list_filter = ('genre', 'release_year')


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('album', 'author', 'rating', 'created_at')