"""Any public TikTok video as JSON (plays, likes, comments, shares, saves). 1 credit.
Docs: https://igramapi.com/tiktok-video-api/
Run:  python tiktok/video.py https://www.tiktok.com/@user/video/1234567890
      (vm.tiktok.com short links and bare ids work too)
"""

import sys

sys.path.insert(0, ".")
from igramapi import get  # noqa: E402

video = get("/v1/tiktok/videos", url=sys.argv[1])
print(f"@{video['author']['username']}: {video['description'][:80]}")
print(f"plays={video['plays']:,} likes={video['likes']:,} comments={video['comments']:,} shares={video['shares']:,} saves={video['saves']:,}")
for fmt in video.get("formats", [])[:3]:
    print(f"  {fmt['quality']}  {fmt['width']}x{fmt['height']}")
