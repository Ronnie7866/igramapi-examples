// Instagram profile and follower count by username. 1 credit.
// Docs: https://igramapi.com/instagram-profile-api/
// Run:  node instagram/profile.mjs natgeo
import { get } from "../igramapi.mjs";

const { profile } = await get(`/v1/profiles/${process.argv[2] ?? "instagram"}`);
console.log(`@${profile.username} (${profile.full_name})`);
console.log(`followers: ${profile.followers}  following: ${profile.following}  posts: ${profile.posts_count}`);
