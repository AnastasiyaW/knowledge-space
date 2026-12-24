// Checks functions/_middleware.js and docs/_routes.json. Exit 0 = every check passed.
// Usage: node tests/markdown_negotiation_harness.mjs
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const { onRequest, prefersMarkdown } = await import(new URL("../functions/_middleware.js", import.meta.url));

const BROWSER = "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8";
assert.equal(prefersMarkdown("text/markdown, text/html, */*"), true, "Claude Code's header");
assert.equal(prefersMarkdown("text/markdown"), true);
for (const accept of [BROWSER, "*/*", "", null, "text/markdown;q=0", "text/html, text/markdown;q=0.5", "text/markdown;q=x"]) {
  assert.equal(prefersMarkdown(accept), false, `${accept} gets HTML`);
}

const FILES = { "/kafka/x/index.md": "# X", "/llms.txt": "# Index" };
async function get(path, accept, { method = "GET", status = 200 } = {}) {
  const request = new Request(`https://happyin.space${path}`, { method, headers: accept ? { Accept: accept } : {} });
  const env = {
    ASSETS: {
      fetch: async (url) => {
        const body = FILES[new URL(url).pathname];
        return new Response(body ?? "missing", { status: body ? 200 : 404, headers: { "X-Robots-Tag": "noindex" } });
      },
    },
  };
  const next = async () => new Response(status === 304 ? null : "<html>", { status, headers: { "Content-Type": "text/html", "Content-Signal": "search=yes" } });
  return onRequest({ request, env, next });
}

{
  const r = await get("/kafka/x/", "text/markdown, text/html, */*");
  assert.equal(await r.text(), "# X");
  assert.equal(r.headers.get("Content-Type"), "text/markdown; charset=utf-8");
  assert.equal(r.headers.get("Vary"), "Accept");
  assert.equal(r.headers.get("Link"), '<https://happyin.space/kafka/x/>; rel="canonical"');
  assert.equal(r.headers.get("X-Robots-Tag"), null, "the article URL itself stays indexable");
}
{
  const r = await get("/kafka/x/", BROWSER);
  assert.equal(await r.text(), "<html>");
  assert.equal(r.headers.get("Vary"), "Accept", "a cache must keep the two forms apart");
  assert.equal(r.headers.get("Content-Signal"), "search=yes", "static headers survive");
}
assert.equal(await (await get("/", "text/markdown")).text(), "# Index", "the home page answers with llms.txt");
assert.equal(await (await get("/no-twin/", "text/markdown")).text(), "<html>", "no Markdown file -> HTML");
assert.equal((await get("/gone/", "text/markdown", { status: 404 })).status, 404, "a missing page stays 404");
assert.equal((await get("/kafka/x/", BROWSER, { status: 304 })).status, 304);
assert.equal(await (await get("/kafka/x/", "text/markdown", { method: "HEAD" })).text(), "");
assert.equal((await get("/api/feedback/", "text/markdown")).headers.get("Vary"), null, "the API is untouched");
assert.equal(await (await get("/kafka/x/", "text/markdown", { method: "POST" })).text(), "<html>");

const routes = JSON.parse(readFileSync(new URL("../docs/_routes.json", import.meta.url), "utf-8"));
const excluded = (path) => routes.exclude.some((r) => (r.endsWith("*") ? path.startsWith(r.slice(0, -1)) : path === r));
for (const path of ["/ks/hi/new.txt", "/assets/a.css"]) assert.equal(excluded(path), true, `${path} runs no code`);
for (const path of ["/ads.txt", "/indexnow-key.txt", "/api/feedback", "/kafka/x/"]) {
  assert.equal(excluded(path), false, `${path} is answered by a function`);
}
console.log("PASS markdown negotiation");
