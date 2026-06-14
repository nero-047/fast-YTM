from app.clients.ytmusic_client import YTMusicClient


class SearchService:
    def __init__(self, ytmusic: YTMusicClient):
        self.ytmusic = ytmusic

    def search(self, query: str):
        return self.ytmusic.search(query)