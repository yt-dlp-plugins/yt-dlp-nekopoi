import time

from yt_dlp.extractor.common import InfoExtractor


class PlayMogoIE(InfoExtractor):
    IE_NAME = "playmogo"
    _VALID_URL = r"https?://playmogo\.com/e/(?P<id>\w+)$"
    # https://playmogo.com/e/f8sjjstfcwna

    def _real_extract(self, url: str):
        video_id: str = self._match_id(url=url)
        webpage: str = self._download_webpage(url_or_request=url, video_id=video_id)
        pass_md5_path, token = self._search_regex(
           pattern= r'\$\.get\(\s*[\'"](/pass_md5/[^\'"]+/([^/\'"]+))[\'"]',
            string=webpage,
            name="pass_md5",
            group=(1, 2),
        )

        cloudatacdn_url: str = self._download_webpage(
            url_or_request=f"https://playmogo.com{pass_md5_path}", video_id=video_id
        )
        video_url = f"{cloudatacdn_url}ambatukam1?token={token}&expiry={int(time.time() * 100)}"

        meta = self._request_webpage(url_or_request=video_url, video_id=video_id, headers={"referer": "https://playmogo.com/"})

        print(meta.headers)

        return {
            "id": video_id,
            "title": video_id,
            "url": video_url,
            "ext": "mp4",
            "http_headers": {
                "referer": "https://playmogo.com",
            },
        }
