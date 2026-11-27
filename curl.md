# cURL one-liners

Replace `YOUR_API_KEY` with a key from https://app.igramapi.com (100 free credits a month).

```bash
# Instagram profile and follower count (1 credit)
curl "https://api.igramapi.com/v1/profiles/natgeo" -H "Authorization: Bearer YOUR_API_KEY"

# Instagram hashtag top posts (2 credits, paid plans)
curl "https://api.igramapi.com/v1/hashtags/streetphotography?limit=12" -H "Authorization: Bearer YOUR_API_KEY"

# TikTok video data from a link (1 credit)
curl "https://api.igramapi.com/v1/tiktok/videos?url=https://www.tiktok.com/@user/video/1234567890" -H "Authorization: Bearer YOUR_API_KEY"

# TikTok video without the watermark (2 credits)
curl -X POST "https://api.igramapi.com/v1/tiktok/downloads" -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" -d '{"type":"video","url":"https://www.tiktok.com/@user/video/1234567890"}'

# Facebook video with HD/SD MP4 links (1 credit)
curl "https://api.igramapi.com/v1/facebook/videos?url=https://www.facebook.com/watch/?v=1234567890" -H "Authorization: Bearer YOUR_API_KEY"
```
