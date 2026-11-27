"""Top posts and reels for an Instagram hashtag. 2 credits per page (paid plans).
Docs: https://igramapi.com/instagram-hashtag-api/
Run:  python instagram/hashtag.py streetphotography
"""

import sys

sys.path.insert(0, ".")
from igramapi import get  # noqa: E402

tag = sys.argv[1] if len(sys.argv) > 1 else "streetphotography"
data = get(f"/v1/hashtags/{tag}", limit=12)
print(data["title"])
for item in data["items"]:
    print(item["shortcode"], item["media_type"], (item.get("caption") or "")[:60].replace("\n", " "))
