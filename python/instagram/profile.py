"""Instagram profile and follower count by username. 1 credit.
Docs: https://igramapi.com/instagram-profile-api/
Run:  python instagram/profile.py natgeo
"""

import sys

sys.path.insert(0, ".")
from igramapi import get  # noqa: E402

username = sys.argv[1] if len(sys.argv) > 1 else "instagram"
profile = get(f"/v1/profiles/{username}")["profile"]

print(f"@{profile['username']} ({profile['full_name']})")
print(f"followers: {profile['followers']:,}  following: {profile['following']:,}  posts: {profile['posts_count']:,}")
print(f"verified: {profile['is_verified']}  private: {profile['is_private']}")
