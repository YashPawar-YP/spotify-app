import requests
from spotipy import *
from spotipy.oauth2 import SpotifyOAuth

#thinking of giving client id and secret in main file 

class User:
  
  def __init__(self, cl_id, key):
    self.id = cl_id
    self.auth_key = key
  
  def authenticate_spotify(self, is_public):
    scope = "playlist-modify-public" if is_public else "playlist-modify-private" # NOTE: Spotify requires "playlist-modify" not "modify-playlist"

    sp = Spotify( auth_manager = SpotifyOAuth (
      client_id = self.id,
      client_secret = self.auth_key,
      scope = scope,
      redirect_uri = "http://127.0.0.1:8888/callback", # Required for Spotify Auth
      show_dialog = True,
      open_browser = True,
    ))
    
    # Fetching the actual Spotify user's ID, not developer Client ID
    user_id = sp.current_user()["id"]

    return sp, user_id

  def get_user_inputs(self):
    artist = input("Artists u loved the most: ")
    song_no = int(input("Top N songs playlist u need. N: "))
    playlist_name = input("Any custom playlist name u want: ")
    choice = input("Do u want a public playlist(Y/N): ")

    user_pref = {
      "artist" : artist,
      "no-of-songs": song_no,
      "playlist-name": playlist_name,
      "public": choice,
    }

    return user_pref