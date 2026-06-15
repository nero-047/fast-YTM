from clients.ytmusic_client import YTMusicClient

ytmusic_client = YTMusicClient()


def get_ytmusic():
    return ytmusic_client


def get_ytmusic_client():
    return ytmusic_client