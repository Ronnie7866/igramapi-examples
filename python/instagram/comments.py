"""Public comments of an Instagram post or reel, exported to CSV. 2 credits per page.
Docs: https://igramapi.com/instagram-comments-api/
Run:  python instagram/comments.py https://www.instagram.com/p/SHORTCODE/
"""

import csv
import re
import sys

sys.path.insert(0, ".")
from igramapi import all_pages  # noqa: E402

link = sys.argv[1] if len(sys.argv) > 1 else "https://www.instagram.com/p/SHORTCODE/"
shortcode = re.search(r"/(?:p|reel|tv)/([^/?#]+)", link).group(1) if "/" in link else link

with open(f"comments-{shortcode}.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["id", "username", "text", "likes", "replies", "created_at"])
    count = 0
    for comment in all_pages(f"/v1/media/{shortcode}/comments", max_pages=5, limit=50):
        writer.writerow([comment["id"], comment["author"]["username"], comment["text"], comment["like_count"], comment["reply_count"], comment["created_at"]])
        count += 1
print(f"saved {count} comments to comments-{shortcode}.csv")
