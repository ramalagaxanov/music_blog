# Indigo Beats — Music Blog (Django, no database)

A simple three-page music blog built with Django as a class assignment.
All content (3 fictional artists, 5 fictional tracks) lives in plain Python
lists in `blogApp/views.py` — **no database, no migrations**.

## Routes

| Route       | View       | Response                                             |
|-------------|------------|------------------------------------------------------|
| `/`         | `home`     | Blog introduction (`render`, extends `base.html`)    |
| `/artists/` | `artists`  | 3 fictional artists as cards (`render`)              |
| `/playlist/`| `playlist` | 5 fictional tracks as an ordered list (`render`)     |
| `/live/`    | `live`     | Plain `HttpResponse`: `Music blog is online`         |

All three pages link to each other through the navigation in `base.html`.

## Setup

```bash
# 1. Enter the project folder (the one containing manage.py)
cd music_blog

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Linux / macOS
# venv\Scripts\activate         # Windows (cmd: venv\Scripts\activate.bat)

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the development server (no `migrate` needed — no database is used)
python manage.py runserver

# 5. Open in a browser
#    http://127.0.0.1:8000/
#    http://127.0.0.1:8000/artists/
#    http://127.0.0.1:8000/playlist/
#    http://127.0.0.1:8000/live/   -> "Music blog is online"
```

Tested with Python 3.11 and Django 5.2 (`python -m django --version`).

## Project structure

```
music_blog/
├── manage.py
├── requirements.txt
├── README.md
├── blog/                        # project package
│   ├── settings.py              # DIRS + STATICFILES_DIRS registered here
│   ├── urls.py                  # include("blogApp.urls")
│   └── wsgi.py / asgi.py
├── blogApp/                     # the app
│   ├── urls.py                  # app routes (home, live, artists, playlist)
│   ├── views.py                 # HttpResponse + render views, fictional data
│   ├── templates/blogApp/
│   │   ├── home.html            # extends base.html
│   │   ├── artists.html         # extends base.html — artist cards
│   │   └── playlist.html        # extends base.html — ordered track list
│   └── static/blogApp/css/
│       └── style.css            # page-specific styles (cards, playlist rows)
├── templates/                   # project-level templates
│   └── base.html                # header, nav, content block, footer
└── static/                      # project-level static files
    └── css/
        └── global.css           # shared styles (layout, header, nav, footer)
```

## Design notes

- Indigo (`#4f46e5`) & pink (`#ec4899`) theme, defined as CSS variables in `global.css`.
- Artists are rendered as cards (`.artist-card` grid).
- Playlist rows alternate backgrounds via `:nth-child(odd/even)`.
- Shared styles live in `static/css/global.css`; page-specific styles in
  `blogApp/static/blogApp/css/style.css`. Both are loaded with `{% load static %}`.
- The default admin/auth/sessions apps were removed from `INSTALLED_APPS`
  because the project uses no database; `ALLOWED_HOSTS = ["*"]` is a
  development-only convenience.
