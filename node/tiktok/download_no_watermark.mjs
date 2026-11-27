// Download a TikTok video without the watermark. 2 credits.
// Docs: https://igramapi.com/tiktok-downloader-api/
// Run:  node tiktok/download_no_watermark.mjs https://www.tiktok.com/@user/video/1234567890
import { mkdir, writeFile } from "node:fs/promises";
import { post } from "../igramapi.mjs";

const file = await post("/v1/tiktok/downloads", { type: "video", url: process.argv[2], quality: "best" });
const bytes = Buffer.from(await (await fetch(file.download_url)).arrayBuffer());
await mkdir("downloads", { recursive: true });
await writeFile(`downloads/${file.filename}`, bytes);
console.log(`saved downloads/${file.filename} (${bytes.length} bytes)`);
