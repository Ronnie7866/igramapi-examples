# IGramAPI examples: Instagram, TikTok and Facebook data API

Copy-paste examples in **Python, Node.js, PHP and cURL** for [IGramAPI](https://igramapi.com/), a REST API that returns public
Instagram, TikTok and Facebook data as JSON: profiles and follower counts, posts, reels, comments, hashtags, video data
and video downloads without the watermark. No Instagram or TikTok login, no App Review.

Get a free key with 100 credits a month (no card): https://app.igramapi.com/register

```bash
export IGRAMAPI_KEY=your_key      # Windows PowerShell: $env:IGRAMAPI_KEY="your_key"
```

## Instagram API

| Example | Python | Node.js | Endpoint | Credits |
|---|---|---|---|---|
| [Profile and follower count](https://igramapi.com/instagram-profile-api/) | [profile.py](python/instagram/profile.py) | [profile.mjs](node/instagram/profile.mjs) | `GET /v1/profiles/{username}` | 1 |
| [All posts of a profile](https://igramapi.com/instagram-posts-api/) | [posts.py](python/instagram/posts.py) | | `GET /v1/profiles/{username}/posts` | 1 per page |
| [Hashtag top posts](https://igramapi.com/instagram-hashtag-api/) | [hashtag.py](python/instagram/hashtag.py) | [hashtag.mjs](node/instagram/hashtag.mjs) | `GET /v1/hashtags/{tag}` | 2 per page |
| [Comments to CSV](https://igramapi.com/instagram-comments-api/) | [comments.py](python/instagram/comments.py) | [comments.mjs](node/instagram/comments.mjs) | `GET /v1/media/{shortcode}/comments` | 2 per page |
| [Compare profiles side by side](https://igramapi.com/instagram-profile-api/) | [compare_profiles.py](python/instagram/compare_profiles.py) | | `GET /v1/profiles/{username}` | 1 per profile |

Prices: [Instagram API pricing](https://igramapi.com/instagram-api-pricing/). Moving from instagrapi? See the [instagrapi alternative](https://igramapi.com/compare/instagrapi-alternative/).

## TikTok API

| Example | Python | Node.js | Endpoint | Credits |
|---|---|---|---|---|
| [Video data from a link](https://igramapi.com/tiktok-video-api/) | [video.py](python/tiktok/video.py) | [video.mjs](node/tiktok/video.mjs) | `GET /v1/tiktok/videos?url=` | 1 |
| [Download without watermark](https://igramapi.com/tiktok-downloader-api/) | [download_no_watermark.py](python/tiktok/download_no_watermark.py) | [download_no_watermark.mjs](node/tiktok/download_no_watermark.mjs) | `POST /v1/tiktok/downloads` | 2 |
| [Profile and followers](https://igramapi.com/tiktok-profile-api/) | [profile.py](python/tiktok/profile.py) | | `GET /v1/tiktok/profiles/{username}` | 1 |

Prices: [TikTok API pricing](https://igramapi.com/tiktok-api-pricing/).

## Facebook API

| Example | Python | Node.js | Endpoint | Credits |
|---|---|---|---|---|
| [Video or reel to MP4 links](https://igramapi.com/facebook-video-api/) | [video.py](python/facebook/video.py) | [video.mjs](node/facebook/video.mjs) | `GET /v1/facebook/videos?url=` | 1 |
| [Post to JSON](https://igramapi.com/facebook-post-api/) | [post.py](python/facebook/post.py) | | `GET /v1/facebook/posts?url=` | 2 |

Prices: [Facebook API pricing](https://igramapi.com/facebook-api-pricing/).

## No-code: n8n

[n8n/](n8n/) has an importable workflow that looks up Instagram profiles into a table. The key stays in an n8n
credential, never in the workflow file.

## Running

```bash
cd python && pip install -r requirements.txt && python instagram/profile.py natgeo
cd node && node instagram/profile.mjs natgeo          # Node 18+, no dependencies
cd php && php instagram_profile.php natgeo
```

More: [cURL one-liners](curl.md) · [Documentation](https://igramapi.com/docs/) · [Interactive API reference](https://api.igramapi.com/docs) · [OpenAPI spec](https://api.igramapi.com/openapi.json)

Errors on our side and invalid requests are refunded automatically; a lookup that finds nothing (404) or a private account still costs its credits. Only public data is returned; use it lawfully and in line
with each platform's terms. IGramAPI is independent and not affiliated with Instagram, Meta, TikTok or ByteDance.

License: MIT
