"""Facebook reel or video link to JSON with direct HD and SD MP4 links. 1 credit.
Docs: https://igramapi.com/facebook-video-api/
Run:  python facebook/video.py https://www.facebook.com/watch/?v=1234567890
"""

import sys

sys.path.insert(0, ".")
from igramapi import get  # noqa: E402

video = get("/v1/facebook/videos", url=sys.argv[1])
print(video.get("caption"))
print("stats:", video.get("stats"))
print("HD:", video["video"].get("hd_url"))
print("SD:", video["video"].get("sd_url"))
