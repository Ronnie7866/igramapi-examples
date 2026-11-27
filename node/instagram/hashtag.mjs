// Top posts and reels for an Instagram hashtag. 2 credits per page (paid plans).
// Docs: https://igramapi.com/instagram-hashtag-api/
// Run:  node instagram/hashtag.mjs streetphotography
import { get } from "../igramapi.mjs";

const data = await get(`/v1/hashtags/${process.argv[2] ?? "streetphotography"}`, { limit: 12 });
console.log(data.title);
for (const item of data.items) console.log(item.shortcode, item.media_type, (item.caption ?? "").slice(0, 60));
