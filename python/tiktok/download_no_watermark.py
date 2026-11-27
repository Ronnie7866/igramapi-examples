"""Download a TikTok video without the watermark. 2 credits.
Docs: https://igramapi.com/tiktok-downloader-api/
Run:  python tiktok/download_no_watermark.py https://www.tiktok.com/@user/video/1234567890
"""

import os
import sys

import requests

sys.path.insert(0, ".")
from igramapi import post  # noqa: E402

file = post("/v1/tiktok/downloads", {"type": "video", "url": sys.argv[1], "quality": "best"})
os.makedirs("downloads", exist_ok=True)
target = os.path.join("downloads", file["filename"])
with requests.get(file["download_url"], stream=True, timeout=300) as response:
    response.raise_for_status()
    with open(target, "wb") as out:
        for chunk in response.iter_content(1 << 16):
            out.write(chunk)
print(f"saved {target} ({file['size_bytes']:,} bytes)")
