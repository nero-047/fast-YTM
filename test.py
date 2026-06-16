from ytmusicapi import YTMusic

yt = YTMusic()

charts = yt.get_charts("ZZ")

print(charts.keys())