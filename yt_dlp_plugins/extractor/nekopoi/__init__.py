from yt_dlp_plugins.extractor.nekopoi.nekopoi import NekopoiIE
from yt_dlp_plugins.extractor.nekopoi.playmogo import PlayMogoIE

for _cls in (NekopoiIE, PlayMogoIE):
    _cls.__module__ = "yt_dlp_plugins.extractor.nekopoi"

