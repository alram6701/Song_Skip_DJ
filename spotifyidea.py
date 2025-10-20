

import time
import subprocess

timepoints_to_skip = [10, 30, 60]

def skip_song():
    osa_script = 'tell application "Spotify" to next track'
    subprocess.run(["osascript", "-e", osa_script])

    #loopppp
while True:
    try:
        # what current
        osa_script = 'tell application "Spotify" to player position'
        result = subprocess.run(["osascript", "-e", osa_script], capture_output=True, text=True)
        current_position = int(result.stdout.strip())
        
        # matches current with wanting skipped
        if current_position in timepoints_to_skip:
            skip_song()
 




import time
import subprocess
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from spotipy.oauth2 import SpotifyClientCredentials
import pandas as pd

CLIENT_ID = "!!!!!"
CLIENT_SECRET = “!!!”
sp=spotipy.Spotify(auth_manager=SpotifyClientCredentials(client_id="CLIENT_ID",client_secret="CLIENT_SECRET"))


timepoints_to_skip = [10, 30, 60]

def skip_song(user_id, playlist_id):
    sp.next_track()

    while True:
    try:
        # current
        current_track = sp.current_playback()
        if current_track:
            current_position = current_track['progress_ms'] / 1000 #SECONDSSSSSSSS

            # MATHCES WIHT SKIPPED
            if int(current_position) in timepoints_to_skip:
                skip_song(sp)


                # needed except and end loopppp
                
        time.sleep(1)
    except KeyboardInterrupt:
        break
#sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    #client_id='!!',
    #client_secret='!!',
    #redirect_uri='https://open.spotify.com/playlist/37i9dQZF1DZ06evO3ZnsAw?s#i=CYGg2uRvRnaXCf6UP02dVA',
    #scope='user-modify-playback-state',
    #cache_path='.cache'))
sp=skip_song("1rf3dBXh3vWJ4SEcYurPHt", "blz7phwupaew8y3me8c5gvja5")
df=skip_song




import os
import random
import string
import urllib.parse
import requests

client_id = '!!!'
redirect_uri = 'http://localhost:8080'

def generate_random_string(length):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def generate_code_challenge(code_verifier):
    from hashlib import sha256
    code_challenge = sha256(code_verifier.encode()).hexdigest()
    return code_challenge

code_verifier = generate_random_string(128)
code_challenge = generate_code_challenge(code_verifier)

state = generate_random_string(16)
scope = 'user-read-private user-read-email'
#????
code_verifier_storage = code_verifier

args = {
    'response_type': 'code',
    'client_id': client_id,
    'scope': scope,
    'redirect_uri': redirect_uri,
    'state': state,
    'code_challenge_method': 'S256',
    'code_challenge': code_challenge
}

# make url
auth_url = 'https://accounts.spotify.com/authorize?' + urllib.parse.urlencode(args)

print(auth_url)


import subprocess
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from spotipy.oauth2 import SpotifyOAuth
#CLIENT_ID = "!!"
#Client_SECRET = "!!"
import time
import os
import json
from pprint import pprint
import os


# Set your Spotify API credentials as environment variables
os.environ["SPOTIPY_CLIENT_ID"] = "!!!"
os.environ["SPOTIPY_CLIENT_SECRET"] = "!!!"
os.environ["SPOTIPY_REDIRECT_URI"] = "https://api.spotify.com/v1/me/player/next"

scope = "user-modify-playback-state"


#client_credentials_manager = SpotifyClientCredentials(client_id=SPOTIPY_CLIENT_ID, client_secret=SPOTIPY_CLIENT_SECRET)

#sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)sp_oauth = SpotifyOAuth(scope=scope)

token_info = sp_oauth.get_access_token()

if token_info:
    # Create a Spotify instance with the access token
    sp = spotipy.Spotify(auth=token_info['access_token'])


client_credentials_manager = spotipy.oauth2.SpotifyClientCredentials(SPOTIPY_CLIENT_ID, SPOTIPY_CLIENT_SECRET) 
sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)

client_credentials_manager = spotipy.oauth2.SpotifyClientCredentials() 
sp= spotipy.Spotify(client_credentials_manager=client_credentials_manager)

scope="user-modify-playback-state"
client_credentials_manager = spotipy.oauth2.SpotifyClientCredentials() 
sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)


device_id = "{!!}"  
scope = "user-modify-playback-state"

sp = spotipy.Spotify(auth_manager=spotipy.oauth2.SpotifyOAuth(client_id=SPOTIPY_CLIENT_ID,
                                                              client_secret=SPOTIPY_CLIENT_SECRET,
                                                              redirect_uri=SPOTIPY_REDIRECT_URI,
                                                              scope=scope))
sp.next_track(device_id)










#def skip_to_next_track():
    #sp.next_track()

#def skip_to_30_seconds():
    #sp.seek_track(30)

#def main():
    #while True:
        #playback_info = sp.current_playback()

        #if playback_info is not None:
            #if playback_info['is_playing']:
               # time.sleep(30)

               # time.sleep(30)
                #skip_to_next_track()
       # time.sleep(10)

#if __name__ == "__main__":
   # main()



