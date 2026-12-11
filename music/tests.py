from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from .models import Genre, Album

User = get_user_model()


class MusicLibraryTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpassword123'
        )

        self.genre = Genre.objects.create(
            name='Rock',
            description='Rock music'
        )

        self.album = Album.objects.create(
            title='Test Album',
            artist='Test Artist',
            release_year=2020,
            genre=self.genre,
            author=self.user
        )

    def test_homepage_loads(self):
        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)

    def test_album_detail_loads(self):
        response = self.client.get(
            reverse('album_detail', kwargs={'pk': self.album.pk})
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Album')

    def test_album_appears_on_homepage(self):
        response = self.client.get(reverse('home'))

        self.assertContains(response, 'Test Album')