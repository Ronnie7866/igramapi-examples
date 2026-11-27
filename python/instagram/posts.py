"""Every recent post of a public Instagram profile, page by page. 1 credit per page.
Docs: https://igramapi.com/instagram-posts-api/
Run:  python instagram/posts.py natgeo
"""

import sys

sys.path.insert(0, ".")
from igramapi import all_pages  # noqa: E402

username = sys.argv[1] if len(sys.argv) > 1 else "instagram"
for post in all_pages(f"/v1/profiles/{username}/posts", max_pages=3):
    caption = (post.get("caption") or "").replace("\n", " ")[:60]
    print(f"{post['shortcode']}  {post['type']:<8} likes={post['like_count']:<8} comments={post['comment_count']:<6} {caption}")
