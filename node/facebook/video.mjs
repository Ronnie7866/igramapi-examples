// Facebook reel or video link to JSON with direct HD and SD MP4 links. 1 credit.
// Docs: https://igramapi.com/facebook-video-api/
// Run:  node facebook/video.mjs https://www.facebook.com/watch/?v=1234567890
import { get } from "../igramapi.mjs";

const video = await get("/v1/facebook/videos", { url: process.argv[2] });
console.log(video.caption);
console.log("HD:", video.video?.hd_url);
console.log("SD:", video.video?.sd_url);
