import os
from dotenv import load_dotenv
from user import User
from spotify import Search

load_dotenv()
CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("SECRET")

# don't need to call user.authenticate_spotify() here because 
# Search class triggers it inside its __init__ automatically
user = User(CLIENT_ID, CLIENT_SECRET)
user_pref = user.get_user_inputs()

search_engine = Search(user, user_pref)

track_uri = search_engine.get_artist_songs()

playlist_id = search_engine.duplicate_playlist_check()

search_engine.push_playlist(playlist_id, track_uri)

print("Hooray!! Playlist is now pushed to your account.")