/**
 * GET /indexnow-key.txt - the IndexNow key, so Bing, Yandex and the other IndexNow engines can
 * confirm that a submission from .github/workflows/indexnow.yml comes from this host.
 * The key lives only in the Pages environment variable INDEXNOW_KEY and the repository secret
 * of the same name, never in git: the public-repo push scan blocks a committed 32-char token.
 * IndexNow accepts any keyLocation on the same host (indexnow.org/documentation, "keyLocation").
 */
const KEY = /^[A-Za-z0-9-]{8,128}$/;

export async function onRequestGet({ env }) {
  const key = String(env.INDEXNOW_KEY || "").trim();
  if (!KEY.test(key)) {
    return new Response("Not found\n", {
      status: 404,
      headers: { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store" },
    });
  }
  return new Response(key, {
    headers: { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "public, max-age=3600" },
  });
}
