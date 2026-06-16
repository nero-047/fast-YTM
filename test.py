from ytmusicapi import YTMusic

yt = YTMusic(location="IN")

moods = yt.get_song_credits("MPTCiKLU7z_xdYQ")

print(moods)