// Tiny helper shared by the Node.js examples (Node 18+, no dependencies). Set IGRAMAPI_KEY in your environment.
const BASE_URL = "https://api.igramapi.com";

function key() {
  const value = process.env.IGRAMAPI_KEY;
  if (!value) {
    console.error("Set IGRAMAPI_KEY first. Get a free key (100 credits a month) at https://app.igramapi.com/register");
    process.exit(1);
  }
  return value;
}

async function call(method, path, { params, body } = {}) {
  const url = new URL(BASE_URL + path);
  for (const [name, value] of Object.entries(params ?? {})) if (value != null) url.searchParams.set(name, value);
  const response = await fetch(url, {
    method,
    headers: { Authorization: `Bearer ${key()}`, ...(body ? { "Content-Type": "application/json" } : {}) },
    body: body ? JSON.stringify(body) : undefined,
  });
  const data = await response.json();
  if (!response.ok) throw new Error(`${response.status} ${data.error?.code}: ${data.error?.message}`);
  return data;
}

export const get = (path, params) => call("GET", path, { params });
export const post = (path, body) => call("POST", path, { body });

/** Yields items page by page, following page.end_cursor until has_next_page is false. */
export async function* allPages(path, params = {}, maxPages = 10) {
  let cursor;
  for (let i = 0; i < maxPages; i++) {
    const data = await get(path, { ...params, cursor });
    yield* data.items ?? [];
    if (!data.page?.has_next_page) return;
    cursor = data.page.end_cursor;
  }
}
