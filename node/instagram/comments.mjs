// Public comments of an Instagram post or reel. 2 credits per page.
// Docs: https://igramapi.com/instagram-comments-api/
// Run:  node instagram/comments.mjs SHORTCODE
import { allPages } from "../igramapi.mjs";

for await (const comment of allPages(`/v1/media/${process.argv[2]}/comments`, { limit: 50 }, 3)) {
  console.log(`@${comment.author.username}: ${comment.text}`);
}
