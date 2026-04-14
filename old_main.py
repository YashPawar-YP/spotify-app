from bs4 import BeautifulSoup
import requests
from dotenv import load_dotenv
import os
import spotipy
from spotipy import SpotifyOAuth

load_dotenv()
CLIENT_ID = os.getenv("ID")
CLIENT_SECRET = os.getenv("SECRET")

user_date = input(
    "Which year do you want to travel to? Type data in this format YYYY-MM-DD: "
)
header = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36"
}

URL = "https://www.billboard.com/charts/hot-100/" + user_date
response = requests.get(
    url=URL, 
    headers=header
    )
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

music = soup.select(selector="li ul li h3", id="title-of-a-story")
music_names = [music_name.getText().strip() for music_name in music]

sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        scope="playlist-modify-private",
        redirect_uri="http://127.0.0.1:8888/callback",
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        show_dialog=True,
        open_browser=True,
    )
)
user_id = sp.current_user()["id"]

song_uri = []
year = user_date.split("-")[0]
for song in music_names:
    result = sp.search(q=f"track:{song} year:{year}", type="track")
    print(result)

    try:
        uri = result["tracks"]["items"][0]["uri"]
        song_uri.append(uri)
    except:
        print(f"{song} is not avilable on spotify. Skipped")

playlist = sp.user_playlist_create(
    user=user_id,
    name=f"{user_date} Billboard 100",
    public=False
    )

sp.playlist_add_items(playlist_id=playlist["id"], items=song_uri)