from user import User

class Search:
  
  def __init__(self, user: User, user_pref: dict):
    self.is_public = True if str(user_pref["public"]).strip().upper() == "Y" else False
    self.sp, self.user_id = user.authenticate_spotify(self.is_public)
    self.artist = user_pref["artist"]
    self.top_n = user_pref["no-of-songs"]
    self.playlist_name = user_pref["playlist-name"]

  def get_artist_songs(self):
    result = self.sp.search(q = self.artist, type = "artist", limit = 1)
    if not result["artists"]["items"]:
      return []
    else:
      artist_name = result["artists"]["items"][0]["name"]
    
    # 1st thought if checking total tracks of artists and then progressing
    tracks = self.sp.search(q = f"artist:{artist_name}", type = "track", limit = self.top_n)
    track_uri = [track["uri"] for track in tracks["tracks"]["items"]]
    
    actual_num_songs = len(track_uri)
    if actual_num_songs < self.top_n:
      print(f"Artist only had {actual_num_songs} songs found instead of {self.top_n}. Adding all {actual_num_songs} songs.")
    
    # safety check for checking if is empty or not
    if not track_uri or track_uri == 1:
      print("Failed to find tracks. Exiting...")
      return 1
    return track_uri

  def duplicate_playlist_check(self):
    playlists = self.sp.current_user_playlists()["items"] # Fixed Typo: current_user_playlists
    
    for pl in playlists:
      if pl["name"] == self.playlist_name:
        choice = input("The playlist mentioned already exists. Do u want to override it?(Y/N): ")
        if choice.upper() == "N":
          return None # process stop, user declined
        else:
          if pl["id"] is None or pl["id"] == 1:
            print("Failed to find playlist. Exiting...")
            return 1

          return pl["id"] 

    new_playlist = self.sp.user_playlist_create(self.user_id, self.playlist_name, self.is_public, description = "playlist is created by Yash Pawar.")
    
    if new_playlist["id"] is None or new_playlist["id"] == 1:
      
      return 1

    return new_playlist["id"]

  def push_playlist(self, playlist_id, track_uri):
    if track_uri:
      self.sp.playlist_add_items(playlist_id, items = track_uri)