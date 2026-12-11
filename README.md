# Music Library 🎵

A Django web application where users can discover albums, explore music genres, and share their opinions through reviews.

## Features

- Browse the latest albums.
- Search albums by title.
- Filter albums by genre.
- View detailed album information.
- Register, log in, and log out.
- Add new albums.
- Edit and delete your own albums.
- Write reviews and rate albums from 1 to 5.
- Admin panel for managing genres, albums, and reviews.

## Technologies Used

- Python
- Django
- HTML
- CSS
- SQLite
- UV

## Project Structure

- `music` — albums, genres, reviews, and main website functionality.
- `users` — user registration and authentication.
- `mysite` — Django project settings and configuration.

## Installation and Setup

1. Clone the repository.
2. Open the project folder in your terminal.
3. Install dependencies:

```bash
uv sync
```

4. Create a `.env` file in the project root and add:

```env
DJANGO_SECRET_KEY=your-secret-key
```

5. Apply database migrations:

```bash
uv run python manage.py migrate
```

6. Start the development server:

```bash
uv run python manage.py runserver
```

7. Open `http://127.0.0.1:8000/` in your browser.

## Sample Data

The project includes sample genres, albums, reviews, and user accounts for demonstration.

## Author

Created as an individual Django final project.

## Screenshots

### Homepage

![Music Library Homepage](screenshots/homepage.png)
## Demo Account

Username: musicdemo  
Password: amoamoamo123

The demo account can browse albums, add albums, and write reviews.