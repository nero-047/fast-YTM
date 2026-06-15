from ytmusicapi import YTMusic

yt = YTMusic()

print(hasattr(yt, "get_charts"))
print(hasattr(yt, "get_mood_categories"))
print(hasattr(yt, "get_mood_playlists"))