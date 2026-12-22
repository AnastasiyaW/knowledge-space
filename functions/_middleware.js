/**
 * Content negotiation: a client that prefers `text/markdown` gets the article's Markdown
 * (written by hooks/markdown_twin.py) at the same URL; everyone else gets the HTML page.
 * Static folders never reach this code, see docs/_routes.json.
 */

/** True when Accept names text/markdown with a weight no lower than text/html. */
export function prefersMarkdown(accept) {
  let markdown = 0;
  let html = 0;
  for (const part of (accept || "").toLowerCase().split(",")) {
    const [type, ...params] = part.split(";").map((s) => s.trim());
    const weight = params.find((p) => p.startsWith("q="));
    const parsed = weight ? Number(weight.slice(2)) : 1;
    const q = Number.isFinite(parsed) ? parsed : 0;
    if (type === "text/markdown") markdown = q;
    if (type === "text/html") html = q;
  }
  return markdown > 0 && markdown >= html;
}

export async function onRequest({ request, env, next }) {
  const url = new URL(request.url);
  const isPage = url.pathname.endsWith("/") && !url.pathname.startsWith("/api/");
  if (!isPage || (request.method !== "GET" && request.method !== "HEAD")) return next();

  if (prefersMarkdown(request.headers.get("Accept"))) {
    const file = url.pathname === "/" ? "/llms.txt" : `${url.pathname}index.md`;
    const asset = await env.ASSETS.fetch(new URL(file, url));
    if (asset.status === 200) {
      const headers = new Headers(asset.headers);
      headers.set("Content-Type", "text/markdown; charset=utf-8");
      headers.set("Cache-Control", "public, max-age=0, must-revalidate");
      headers.set("Link", `<${url.origin}${url.pathname}>; rel="canonical"`);
      headers.append("Vary", "Accept");
      headers.delete("X-Robots-Tag");
      return new Response(request.method === "HEAD" ? null : asset.body, { status: 200, headers });
    }
  }

  const page = await next();
  const headers = new Headers(page.headers);
  headers.append("Vary", "Accept");
  return new Response(page.body, { status: page.status, statusText: page.statusText, headers });
}
