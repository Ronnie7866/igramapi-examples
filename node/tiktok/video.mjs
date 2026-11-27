// Any public TikTok video as JSON. 1 credit.
// Docs: https://igramapi.com/tiktok-video-api/
// Run:  node tiktok/video.mjs https://www.tiktok.com/@user/video/1234567890
import { get } from "../igramapi.mjs";

const video = await get("/v1/tiktok/videos", { url: process.argv[2] });
console.log(`@${video.author.username}: ${video.description}`);
console.log({ plays: video.plays, likes: video.likes, comments: video.comments, shares: video.shares, saves: video.saves });
