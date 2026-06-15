from ytmusicapi import YTMusic

yt = YTMusic()

results = yt.search("aespa")

print(results[:3])