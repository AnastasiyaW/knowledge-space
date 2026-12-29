// node tests/indexnow_key_harness.mjs - the key is served only when INDEXNOW_KEY is a valid key.
import assert from "node:assert/strict";
import { onRequestGet } from "../functions/indexnow-key.txt.js";

const ok = await onRequestGet({ env: { INDEXNOW_KEY: " abcdef0123456789abcdef0123456789 " } });
assert.equal(ok.status, 200);
assert.equal(await ok.text(), "abcdef0123456789abcdef0123456789");

for (const bad of [undefined, "", "short", "has space inside key", "<script>"]) {
  const r = await onRequestGet({ env: { INDEXNOW_KEY: bad } });
  assert.equal(r.status, 404, `expected 404 for ${JSON.stringify(bad)}`);
}
console.log("indexnow key: ok");
