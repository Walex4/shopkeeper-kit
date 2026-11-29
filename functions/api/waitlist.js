// POST /api/waitlist: add an email to the Shopkeeper Kit Pro waitlist.
//
// Stores only the email, the time and the page it came from (D1 binding "DB",
// table "waitlist", see wrangler.toml). The response is the same whether the
// email was new or already on the list, so the form can't be used to check
// who signed up. Nothing is sent to any third party.

const ALLOWED_HOSTS = new Set(["shopkeeperkit.com", "www.shopkeeperkit.com"]);
const PREVIEW_HOST = "shopkeeper-kit.pages.dev";
const SOURCES = new Set(["home", "about", "help"]);
const EMAIL = /^[^\s@<>()[\]\\,;:"]{1,64}@[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)+$/;
const MAX_BODY = 2048;
const MAX_PER_MINUTE = 20;

const MESSAGES = {
  joined: "You're on the list. We'll email you when Pro opens.",
  invalid: "That email address doesn't look right. Please check it and try again.",
  origin: "Please use the form on shopkeeperkit.com.",
  busy: "Lots of sign-ups right now. Please try again in a minute.",
  down: "The waitlist isn't available right now. Please try again later.",
  big: "That request was too large.",
};

function allowedOrigin(request) {
  const origin = request.headers.get("origin");
  if (!origin) return false;
  try {
    const host = new URL(origin).hostname;
    return ALLOWED_HOSTS.has(host) || host === PREVIEW_HOST || host.endsWith("." + PREVIEW_HOST);
  } catch {
    return false;
  }
}

function reply(request, key, status) {
  const ok = key === "joined";
  const wantsJson = (request.headers.get("accept") || "").includes("application/json");
  if (wantsJson) {
    return new Response(JSON.stringify({ ok, message: MESSAGES[key] }), {
      status,
      headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" },
    });
  }
  if (ok) return Response.redirect(new URL("/joined", request.url).toString(), 303);
  const html =
    '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' +
    "<title>Shopkeeper Kit</title><body style=\"font-family:system-ui,sans-serif;max-width:34rem;margin:15vh auto;padding:0 16px;line-height:1.5\">" +
    "<h1>That didn't work</h1><p>" + MESSAGES[key] + '</p><p><a href="/#pro">Back to the waitlist</a></p></body></html>';
  return new Response(html, { status, headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store" } });
}

async function readFields(request) {
  const type = request.headers.get("content-type") || "";
  if (type.includes("application/json")) {
    const data = await request.json();
    return { email: data.email, website: data.website, source: data.source };
  }
  const form = await request.formData();
  return { email: form.get("email"), website: form.get("website"), source: form.get("source") };
}

export async function onRequestPost({ request, env }) {
  if (!allowedOrigin(request)) return reply(request, "origin", 403);
  const length = Number(request.headers.get("content-length") || 0);
  if (length > MAX_BODY) return reply(request, "big", 413);
  if (!env.DB) return reply(request, "down", 503);

  let fields;
  try {
    fields = await readFields(request);
  } catch {
    return reply(request, "invalid", 400);
  }

  // Honeypot: people never see this field, so anything in it is a bot. Say "joined" and store nothing.
  if (typeof fields.website === "string" && fields.website.trim() !== "") return reply(request, "joined", 200);

  const email = typeof fields.email === "string" ? fields.email.trim().toLowerCase() : "";
  if (email.length < 6 || email.length > 254 || !EMAIL.test(email)) return reply(request, "invalid", 400);
  const source = SOURCES.has(fields.source) ? fields.source : "site";

  try {
    const since = new Date(Date.now() - 60_000).toISOString();
    const recent = await env.DB.prepare("SELECT COUNT(*) AS n FROM waitlist WHERE created_at > ?").bind(since).first();
    if (recent && recent.n >= MAX_PER_MINUTE) return reply(request, "busy", 429);
    await env.DB.prepare("INSERT OR IGNORE INTO waitlist (email, created_at, source) VALUES (?, ?, ?)")
      .bind(email, new Date().toISOString(), source)
      .run();
  } catch {
    return reply(request, "down", 503);
  }
  return reply(request, "joined", 200);
}
