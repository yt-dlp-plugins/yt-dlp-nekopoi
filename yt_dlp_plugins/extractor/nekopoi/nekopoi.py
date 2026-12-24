from yt_dlp.extractor.common import InfoExtractor
from yt_dlp.utils import get_element_by_id


class NekopoiIE(InfoExtractor):
    IE_NAME = "nekopoi"
    _VALID_URL = r"https?://nekopoi\.care/(?P<id>[\w-]+)/"
    # https://nekopoi.care/raw-futanari-jinja-wa-otome-ochinpo-soudansho-episode-2/

    def _real_extract(self, url: str):
        video_id: str = self._match_id(url)
        webpage = self._download_webpage(url_or_request=url, video_id=video_id)

        # NOTE: Gunakan ‘Stream 1’ untuk Streaming dengan Resolusi ‘360P’/’480P’ , Gunakan ‘Stream 2’ Untuk Resolusi ‘720P’, dan ‘Stream 3’ Untuk Alternatif
        for i in range(1, 3 + 2, 1):
            if (
                nkid := get_element_by_id(id=f"nk-stream-{i}", html=webpage, tag="div")
            ) is None:
                continue

            if (
                src := self._search_regex(
                    pattern=r'<iframe[^>]+src=["\']([^"\']+)["\']',
                    string=nkid,
                    name="iframe src",
                    default=None,
                )
            ) is None:
                continue

            if "playmogo" in src:
                meta = self.url_result(url=src, ie="PlayMogo")
                print(meta)
