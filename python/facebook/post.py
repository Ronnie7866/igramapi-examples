"""Facebook post link to JSON: text, photos, videos, reactions. 2 credits.
Docs: https://igramapi.com/facebook-post-api/
Run:  python facebook/post.py https://www.facebook.com/somepage/posts/123
"""

import sys

sys.path.insert(0, ".")
from igramapi import get  # noqa: E402

post = get("/v1/facebook/posts", url=sys.argv[1])
print(post.get("message"))
print("stats:", post.get("stats"))
for item in post.get("media", []):
    print(item["type"], item.get("url"))
