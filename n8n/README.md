# IGramAPI in n8n

`instagram-profiles-workflow.json` looks up a list of Instagram usernames and keeps followers, following, posts and
verification as table columns. Add a Google Sheets, Airtable or database node after **Keep the columns** to store them.

The workflow contains **no API key**. The key lives in an n8n credential, so exporting or sharing the workflow never
exposes it.

## Set up

1. Get a free key (100 credits a month, no card): https://app.igramapi.com/register
2. In n8n: **Credentials → Add credential → Header Auth**. Name it `IGramAPI key`, set
   - Name: `Authorization`
   - Value: `Bearer YOUR_API_KEY`
3. **Workflows → Import from file** and pick `instagram-profiles-workflow.json`.
4. Open the **IGramAPI profile** node and select the `IGramAPI key` credential (n8n asks once after import).
5. Edit the usernames in the **Usernames** node and run it.

## Notes

- Each username is one request and costs 1 credit. The HTTP node sends one request every 2.5 s, well under every
  plan's per-minute limit; raise the batch size on paid plans.
- A missing or private profile returns an error item (404 `profile_not_found` or 403 `private_account`) and the run
  continues. Those lookups still cost their credit; errors on our side (5xx) are refunded.
- Any other endpoint works the same way: change the URL to one from https://igramapi.com/docs/endpoints/.

Status: written against n8n's HTTP Request node v4.2 and Edit Fields node v3.4. It has not yet been import-tested on a
live n8n instance; if a node fails to load on your version, re-create it with the same settings.
