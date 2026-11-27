<?php
// Instagram profile and follower count by username. 1 credit.
// Docs: https://igramapi.com/instagram-profile-api/
// Run:  IGRAMAPI_KEY=... php instagram_profile.php natgeo
$username = $argv[1] ?? 'instagram';
$ch = curl_init("https://api.igramapi.com/v1/profiles/" . urlencode($username));
curl_setopt_array($ch, [
    CURLOPT_HTTPHEADER => ['Authorization: Bearer ' . getenv('IGRAMAPI_KEY')],
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 60,
]);
$data = json_decode(curl_exec($ch), true);
$profile = $data['profile'];
printf("@%s followers=%d following=%d posts=%d\n", $profile['username'], $profile['followers'], $profile['following'], $profile['posts_count']);
