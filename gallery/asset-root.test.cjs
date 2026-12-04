const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const REPO = path.resolve(__dirname, "..");
const ORIGIN = "https://example.test";
const layouts = {
  source: {urlRoot: "/", folder: REPO},
  pages: {urlRoot: "/vietnamese-traditional-colors-patterns/", folder: path.join(REPO, "_site")},
};

async function render(layout, relative, scriptFile, hooks = {}) {
  const {urlRoot, folder} = layouts[layout];
  const location = new URL(urlRoot + relative, ORIGIN);
  const localFile = (request) => {
    const {origin, pathname} = new URL(request, location);
    assert.equal(origin, ORIGIN, `Asset left the site: ${request}`);
    assert.ok(pathname.startsWith(urlRoot), `Asset left the project path: ${pathname}`);
    return path.join(folder, pathname.slice(urlRoot.length));
  };
  const title = !relative || relative.endsWith("/") ? relative + "index.html" : relative;
  const html = await fs.readFile(localFile(urlRoot + title), "utf8");
  const assetRoot = html.match(/data-asset-root="([^"]+)"/)?.[1];
  const elements = new Map();
  const document = {
    documentElement: {dataset: {assetRoot}},
    querySelector(selector) {
      if (!elements.has(selector)) elements.set(selector, {
        value: "", textContent: "", innerHTML: "",
        classList: {add() {}, remove() {}}, style: {},
        addEventListener(event, listener) { this[event] = listener; },
        insertAdjacentHTML(_where, markup) { this.innerHTML += markup; },
      });
      return elements.get(selector);
    },
    querySelectorAll() { return []; },
  };
  Object.assign(document, hooks.document);
  const fetch = async (request) => {
    const body = await fs.readFile(localFile(request), "utf8");
    return {ok: true, text: async () => body, json: async () => JSON.parse(body)};
  };
  const script = await fs.readFile(localFile(scriptFile), "utf8");
  await vm.runInNewContext(script, {document, fetch, location, URL, URLSearchParams, window: {}, ...hooks.globals});
  return {document, localFile};
}

for (const [layout, relative, script] of [
  ["source", "gallery/", "app.js"],
  ["source", "gallery/index.html", "app.js"],
  ["pages", "", "app.js"],
]) {
  test(`${layout} directory route ${relative || "project root"} lists all five studies`, async () => {
    const {document} = await render(layout, relative, script);
    assert.equal(document.querySelector("#result-count").textContent, "5 / 5 COLLECTIONS",
      document.querySelector("#group-grid").innerHTML);
    const grid = document.querySelector("#group-grid").innerHTML;
    assert.equal((grid.match(/<article class="group-card">/g) || []).length, 5);
    assert.doesNotMatch(grid, /<\/article>\s*,/);
  });
}

for (const layout of ["source", "pages"]) {
  test(`all five study pages and main assets load from the ${layout} mount`, async () => {
    const manifest = JSON.parse(await fs.readFile(path.join(REPO, "tokens/index.json"), "utf8"));
    assert.equal(manifest.groups.length, 5);
    const provenance = await fs.readFile(path.join(REPO, "docs/PROVENANCE.md"));
    let linkedGuides = 0;
    for (const group of manifest.groups) {
      const base = layout === "source" ? "gallery/" : "";
      const href = base + "tradition.html?group=" + encodeURIComponent(group.slug);
      const {document, localFile} = await render(layout, href, "tradition.js");
      assert.equal(document.querySelector(".tradition-main").innerHTML, "", group.slug);
      assert.equal(document.querySelector("#tradition-name").textContent, group.name);
      assert.equal(document.querySelector("#palette-count").textContent, group.color_count + " COLOUR REFERENCES");
      assert.ok(document.querySelector("#full-guide").innerHTML);
      assert.match(document.querySelector("#source-summary").innerHTML, /linked sources/);
      await fs.access(localFile(document.querySelector("#tradition-palette-card").src));
      await fs.access(localFile(document.querySelector("#guide-source").href));
      const guide = document.querySelector("#full-guide").innerHTML;
      for (const [, href] of guide.matchAll(/href='([^']*\/docs\/PROVENANCE\.md)'/g)) {
        assert.deepEqual(await fs.readFile(localFile(href)), provenance);
        linkedGuides++;
      }
    }
    assert.ok(linkedGuides > 0, "Verify the provenance links rendered by the actual guides");
  });
}

for (const layout of ["source", "pages"]) {
  test(`study templates expose all three downloads outside the hidden mobile sidebar (${layout})`, async () => {
    const {folder} = layouts[layout];
    const file = path.join(folder, layout === "source" ? "gallery/tradition.html" : "tradition.html");
    const html = await fs.readFile(file, "utf8");
    const palette = html.match(/<section[^>]*id="palette"[^>]*>([\s\S]*?)<\/section>/)?.[1] ?? "";
    const exports = palette.match(/<div class="mobile-exports"[^>]*>([\s\S]*?)<\/div>/)?.[1] ?? "";
    assert.deepEqual([...exports.matchAll(/data-export="([^"]+)"/g)].map(([, id]) => id), ["css", "json", "gpl"]);
  });
}

for (const layout of ["source", "pages"]) {
  for (const [mode, expected] of [
    ["modern", "HEX copied"],
    ["fallback", "HEX copied"],
    ["denied", "Couldn't copy. Select the text and copy it manually."],
    ["unavailable", "Couldn't copy. Select the text and copy it manually."],
    ["throws", "Couldn't copy. Select the text and copy it manually."],
  ]) {
    test(`${layout} palette reports the actual clipboard outcome: ${mode}`, async () => {
      const focused = { restored: 0, focus() { this.restored++; } };
      const scratch = { selected: 0, removed: 0, style: {},
        select() { this.selected++; }, remove() { this.removed++; } };
      let modern = "", legacy = 0;
      const hooks = {
        document: { activeElement: focused, createElement: () => scratch,
          body: {append() {}},
          ...(mode === "unavailable" ? {} : {execCommand(command) {
            assert.equal(command, "copy");
            legacy++;
            if (mode === "throws") throw new Error("Not supported");
            return mode === "fallback";
          }}),
        },
        globals: {navigator: {clipboard: {async writeText(value) {
          modern = value;
          if (mode !== "modern") throw new Error("Permission denied");
        }}}, clearTimeout() {}, setTimeout() {}},
      };
      const base = layout === "source" ? "gallery/" : "";
      const {document} = await render(layout, base + "tradition.html?group=dong-ho", "tradition.js", hooks);
      const target = {closest: () => ({dataset: {copy: "#A12A26"}})};
      document.querySelector("#tradition-palette").click({target});
      await new Promise(resolve => setImmediate(resolve));
      assert.equal(modern, "#A12A26");
      assert.equal(document.querySelector("#toast").textContent, expected);
      assert.equal(legacy, ["fallback", "denied", "throws"].includes(mode) ? 1 : 0);
      assert.equal(scratch.removed, ["modern", "unavailable"].includes(mode) ? 0 : 1);
      assert.equal(focused.restored, scratch.removed);
    });
  }
}
