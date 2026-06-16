from ytmusicapi import YTMusic


class YTMusicClient:
    def __init__(self):
        self.client = YTMusic(location="KR")

    def search(
        self,
        query: str,
        search_type: str | None = None,
        limit: int = 20
    ):
        return self.client.search(
            query=query,
            filter=search_type,
            limit=limit
        )

    def get_artist(self, artist_id: str):
        return self.client.get_artist(artist_id)

    def get_album(self, album_id: str):
        return self.client.get_album(album_id)
    
    def get_playlist(self,playlist_id: str):
        return self.client.get_playlist(playlist_id)
    
    def get_track(self, video_id: str):
        return self.client.get_watch_playlist(
            videoId=video_id
        )

    def get_radio(
        self,
        video_id: str,
        limit: int = 25
    ):
        return self.client.get_watch_playlist(
            videoId=video_id,
            radio=True,
            limit=limit
        )

    def get_lyrics(
        self,
        browse_id: str
    ):
        return self.client.get_lyrics(
            browse_id
        )
    
    def get_charts(
    self,
    country: str = "ZZ"
    ):
        return self.client.get_charts(country)


    def get_mood_categories(self):
        return self.client.get_mood_categories()


    def get_mood_playlists(
        self,
        params: str
    ):
        return self.client.get_mood_playlists(
            params
        )