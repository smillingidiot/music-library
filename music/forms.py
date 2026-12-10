from django import forms
from .models import Album, Review


class AlbumForm(forms.ModelForm):
    class Meta:
        model = Album
        fields = ['title', 'artist', 'release_year', 'genre', 'description']


class ReviewForm(forms.ModelForm):

    rating = forms.IntegerField(
        min_value=1,
        max_value=5,
        help_text="Choose a rating between 1 and 5."
    )

    class Meta:
        model = Review
        fields = ['rating', 'comment']

    class Meta:
        model = Review
        fields = ['rating', 'comment']