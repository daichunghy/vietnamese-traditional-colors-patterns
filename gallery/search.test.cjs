const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const ROOT = path.resolve(__dirname, "..");

async function loadArchive() {
  const elements = new Map();
  const html = await fs.readFile(path.join(__dirname, "index.html"), "utf8");
  const assetRoot = html.match(/data-asset-root="([^"]+)"/)?.[1];
  const document = {
    documentElement: {dataset: {assetRoot}},
    querySelector(selector) {
      if (!elements.has(selector)) elements.set(selector, {
        value: "", textContent: "", innerHTML: "", listeners: new Map(),
        addEventListener(event, callback) { this.listeners.set(event, callback); },
      });
      return elements.get(selector);
    },
  };
  const fetch = async (url) => {
    const file = path.resolve(__dirname, url);
    assert.ok(file.startsWith(ROOT + path.sep));
    const text = await fs.readFile(file, "utf8");
    return {ok: true, json: async () => JSON.parse(text), text: async () => text};
  };
  const code = await fs.readFile(path.join(__dirname, "app.js"), "utf8");
  await vm.runInNewContext(code, {document, fetch, location: {pathname: "/gallery/"}});
  const search = document.querySelector("#search");
  assert.ok(search.listeners.has("input"), "The actual archive registered its search handler");
  const grid = document.querySelector("#group-grid");
  return {
    grid,
    zeroResults: document.querySelector("#empty-state"),
    count: document.querySelector("#result-count"),
    find(query, source = "") {
      document.querySelector("#source").value = source;
      search.value = query;
      search.listeners.get("input")();
      return Array.from(grid.innerHTML.matchAll(/tradition\.html\?group=([^"]+)/g), (match) => match[1]);
    },
  };
}

test("Accentless Vietnamese finds the same traditions as native spelling", async () => {
  const {find} = await loadArchive();
  for (const [plain, native, slug] of [
    ["dong ho", "Đông Hồ", "dong-ho"],
    ["son mai", "Sơn mài", "son-mai"],
    ["bat trang", "Bát Tràng", "gom"],
    ["vang hoa hoe", "Vàng hoa hòe", "dong-ho"],
  ]) {
    const displayed = find(native);
    assert.ok(displayed.includes(slug), native);
    assert.deepEqual(find(plain), displayed, plain);
  }
});

test("Multiword Vietnamese swatch queries ignore case and spacing", async () => {
  const {find} = await loadArchive();
  assert.ok(find("  VANG    HOA HOE ").includes("dong-ho"));
});

test("Decomposed accents match precomposed terms without changing card text", async () => {
  const {find, grid} = await loadArchive();
  assert.ok(find("Đông Hồ".normalize("NFD")).includes("dong-ho"));
  assert.match(grid.innerHTML, /Dong Ho folk paintings/);
});

test("Hex lookup and original filter behavior are preserved", async () => {
  const {find} = await loadArchive();
  assert.ok(find("#B1272D").includes("dong-ho"));
  assert.ok(find("dong ho", "unverified").includes("dong-ho"));
  assert.deepEqual(find("dong ho", "official"), []);
});

test("Unknown searches show an empty state and clearing restores all five collections", async () => {
  const {find, count, zeroResults} = await loadArchive();
  assert.deepEqual(find("không có bộ sưu tập xyz"), []);
  assert.equal(zeroResults.hidden, false);
  assert.equal(count.textContent, "0 / 5 COLLECTIONS");
  assert.equal(find("").length, 5);
  assert.equal(zeroResults.hidden, true);
  assert.equal(count.textContent, "5 / 5 COLLECTIONS");
});
