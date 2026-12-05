const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const ROOT = path.resolve(__dirname, "..");
const ORIGIN = "https://archive.test";
const GROUPS = ["dong-ho", "son-mai", "gom", "lua-ao-dai", "hoa-tiet"];

async function loadStudy(slug) {
  const elements = new Map();
  const document = {
    documentElement: {dataset: {assetRoot: "../"}},
    querySelector(selector) {
      if (!elements.has(selector)) elements.set(selector, {
        value: "", textContent: "", innerHTML: "",
        addEventListener() {},
        insertAdjacentHTML(_position, value) { this.innerHTML += value; },
      });
      return elements.get(selector);
    },
    querySelectorAll() { return []; },
  };
  const fetch = async (url) => {
    const parsed = new URL(url);
    assert.equal(parsed.origin, ORIGIN);
    const file = path.resolve(ROOT, "." + parsed.pathname);
    assert.ok(file.startsWith(ROOT + path.sep));
    const body = await fs.readFile(file, "utf8");
    return {ok: true, text: async () => body, json: async () => JSON.parse(body)};
  };
  const context = vm.createContext({
    document, fetch, URL, URLSearchParams, window: {},
    location: new URL(`${ORIGIN}/gallery/tradition.html?group=${slug}`),
  });
  await vm.runInContext(await fs.readFile(path.join(__dirname, "tradition.js"), "utf8"), context);
  assert.equal(document.querySelector(".tradition-main").innerHTML, "");
  return {document, render(mode) { vm.runInContext(`renderUsecase(${JSON.stringify(mode)})`, context); }};
}

function ratio(bg, fg) {
  function luminance(hex) {
    let digits = hex.slice(1);
    if (digits.length === 3) digits = [...digits].map((digit) => digit.repeat(2)).join("");
    const rgb = digits.match(/.{2}/g).map((channel) => {
      const v = Number.parseInt(channel, 16) / 255;
      return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4;
    });
    return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2];
  }
  const values = [luminance(bg), luminance(fg)].sort((a, b) => b - a);
  return (values[0] + 0.05) / (values[1] + 0.05);
}

test("Material specimen labels retain readable contrast for every published study", async () => {
  const failures = [];
  for (const slug of GROUPS) {
    const {document} = await loadStudy(slug);
    const surface = document.querySelector("#surface-specimen").innerHTML;
    const chips = Array.from(surface.matchAll(/background:(#[\da-f]+);color:(#[\da-f]+)/gi));
    assert.equal(chips.length, 4, slug);
    for (const [, bg, fg] of chips) {
      if (ratio(bg, fg) < 4.5) failures.push(`${slug} ${bg} on ${fg}: ${ratio(bg, fg).toFixed(2)}`);
    }
  }
  assert.deepEqual(failures, []);
});

test("Web and print application text retain readable contrast for every study", async () => {
  const failures = [];
  for (const slug of GROUPS) {
    const {document, render} = await loadStudy(slug);
    for (const mode of ["web", "print"]) {
      render(mode);
      const html = document.querySelector("#usecase-stage").innerHTML;
      const colors = html.match(/--u-bg:(#[\da-f]+);--u-text:(#[\da-f]+)/i);
      assert.ok(colors, `${slug} ${mode}`);
      const [, bg, fg] = colors;
      if (ratio(bg, fg) < 4.5) failures.push(`${slug} ${mode} ${bg} on ${fg}: ${ratio(bg, fg).toFixed(2)}`);
    }
  }
  assert.deepEqual(failures, []);
});
