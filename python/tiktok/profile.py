"""TikTok profile: followers, total likes, videos. 1 credit.
Docs: https://igramapi.com/tiktok-profile-api/
Run:  python tiktok/profile.py tiktok
"""

import sys

sys.path.insert(0, ".")
from igramapi import get  # noqa: E402

p = get(f"/v1/tiktok/profiles/{sys.argv[1] if len(sys.argv) > 1 else 'tiktok'}")
print(f"@{p['username']} ({p['nickname']})  verified={p['is_verified']}")
print(f"followers={p['followers']:,} following={p['following']:,} likes={p['likes']:,} videos={p['videos']:,}")
