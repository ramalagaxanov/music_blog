"""Views for the Music Blog.

/live/     -> plain HttpResponse (step 04, demoed before any templates existed)
/          -> home page        (render)
/artists/  -> artist cards     (render)
/playlist/ -> ordered track list (render)

All content lives in plain Python lists below — no database is used.
"""
from django.http import HttpResponse
from django.shortcuts import render

# --- Fictional content (plain Python data, no database) -----------------------

ARTISTS = [
    {
        "name": "Luna Vega",
        "genre": "Synth-pop",
        "bio": "A night-owl producer from the imaginary city of Port Aurora. "
               "Luna layers glossy analog synths over heartbeat drum machines "
               "and writes choruses that refuse to leave your head.",
    },
    {
        "name": "The Crimson Keys",
        "genre": "Indie Rock",
        "bio": "A four-piece garage band formed in a borrowed basement. "
               "Expect fuzzy guitars, hand-clapped bridges and lyrics about "
               "small towns, big dreams and broken amplifiers.",
    },
    {
        "name": "DJ Nova Ray",
        "genre": "Electronic / House",
        "bio": "A selector who never plays the same set twice. Nova Ray builds "
               "sunset house grooves from vinyl crackle, brass stabs and "
               "basslines deep enough to rearrange your furniture.",
    },
]

TRACKS = [
    {"title": "Neon Skyline", "artist": "Luna Vega", "duration": "3:42"},
    {"title": "Paper Hearts", "artist": "The Crimson Keys", "duration": "4:05"},
    {"title": "Midnight Circuit", "artist": "DJ Nova Ray", "duration": "5:12"},
    {"title": "Velvet Static", "artist": "Luna Vega", "duration": "3:18"},
    {"title": "Glass Horizon", "artist": "The Crimson Keys", "duration": "4:47"},
]

# --- Views ---------------------------------------------------------------------

def live(request):
    """Health-check endpoint: plain text, no template involved."""
    return HttpResponse("Music blog is online")


def home(request):
    """Blog introduction page."""
    return render(request, "blogApp/home.html")


def artists(request):
    """Three fictional artists rendered as cards."""
    return render(request, "blogApp/artists.html", {"artists": ARTISTS})


def playlist(request):
    """Five fictional tracks rendered as an ordered list."""
    return render(request, "blogApp/playlist.html", {"tracks": TRACKS})
