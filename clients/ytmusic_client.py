from functools import lru_cache
from ytmusicapi import YTMusic


class YTMusicClient:
    def __init__(self):
        self.client = YTMusic()

    @lru_cache(maxsize=1000)
    def search(self, query: str):
        return self.client.search(query)

    @lru_cache(maxsize=1000)
    def get_artist(self, artist_id: str):
        return self.client.get_artist(artist_id)

    @lru_cache(maxsize=1000)
    def get_album(self, album_id: str):
        return self.client.get_album(album_id)