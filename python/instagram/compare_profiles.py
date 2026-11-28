"""Compare Instagram profiles side by side: followers, following, posts and verification. 1 credit per profile.
Docs: https://igramapi.com/instagram-profile-api/
Run:  python instagram/compare_profiles.py natgeo nasa instagram
"""

import sys

sys.path.insert(0, ".")
from igramapi import get  # noqa: E402

usernames = sys.argv[1:] or ["natgeo", "nasa"]
rows, failed = [], []
for username in usernames:
    try:
        profile = get(f"/v1/profiles/{username}")["profile"]
    except RuntimeError as error:  # e.g. 404 profile_not_found: that lookup still costs its credit
        failed.append(f"@{username}: {error}")
        continue
    rows.append(
        (f"@{profile['username']}", profile["followers"], profile["following"], profile["posts_count"], profile["is_verified"])
    )

rows.sort(key=lambda row: row[1], reverse=True)
print(f"{'profile':<28}{'followers':>14}{'following':>12}{'posts':>10}  verified")
for name, followers, following, posts, verified in rows:
    print(f"{name:<28}{followers:>14,}{following:>12,}{posts:>10,}  {'yes' if verified else 'no'}")
for line in failed:
    print(line, file=sys.stderr)
