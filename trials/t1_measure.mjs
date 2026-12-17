// t1：箱内 Chromium 真实测量。node t1_measure.mjs [baseUrl]
import { chromium } from "playwright-core"; import fs from "node:fs";
const base = process.argv[2] || "http://127.0.0.1:47107";
const exe = fs.readdirSync(process.env.HOME + "/.cache/ms-playwright").find(d => d.startsWith("chromium-"));
const browser = await chromium.launch({ executablePath: process.env.HOME + "/.cache/ms-playwright/" + exe + "/chrome-linux64/chrome" }).catch(async () => chromium.launch({ executablePath: process.env.HOME + "/.cache/ms-playwright/" + exe + "/chrome-linux/chrome" }));
const page = await browser.newPage(); page.on("pageerror", e => console.error("PAGEERR", e.message)); page.on("console", m => m.type() === "error" && console.error("CONSOLE", m.text())); page.on("response", s => s.status() >= 400 && console.error("HTTP", s.status(), s.url())); page.on("requestfailed", q => console.error("REQFAIL", q.url()));
await page.goto(base + "/trials/measure.html"); await page.waitForFunction(() => window.ready);
const cfg = { profiles: ["noto", "alt"], sizes: [12, 14, 16, 20], widths: [96, 120, 180, 280], lh: 1.5, ns: [1, 3, 11, 100] };
const t0 = Date.now(); const rows = await page.evaluate(c => window.runAll(c), cfg);
// 实际渲染字体：CDP 读取每种语言、每个字体组在 16px 下真正用到的字体
const cdp = await page.context().newCDPSession(page); await cdp.send("DOM.enable"); await cdp.send("CSS.enable");
const S = JSON.parse(fs.readFileSync(new URL("../data/strings.json", import.meta.url)));
const fonts = {};
for (const pf of cfg.profiles) for (const l of S.meta.langs) {
  await page.evaluate(async ([pf, l]) => { const C = window.I18NCore, S = window.STRINGS; document.body.innerHTML = ""; const d = document.createElement("div"); d.id = "probe"; d.lang = l; d.dir = C.dir(l); d.style.font = "16px " + C.PROFILES[pf].stack(l); d.textContent = S.scenarios.filter(s => !s.fmt).map(s => s.t[l]).join(" "); document.body.appendChild(d); void d.offsetHeight; await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); }, [pf, l]);
  const { root } = await cdp.send("DOM.getDocument"); const { nodeId } = await cdp.send("DOM.querySelector", { nodeId: root.nodeId, selector: "#probe" });
  const r = await cdp.send("CSS.getPlatformFontsForNode", { nodeId }); fonts[pf + "|" + l] = r.fonts.map(f => [f.familyName, f.glyphCount]);
}
const ua = await page.evaluate(() => navigator.userAgent);
await browser.close();
const fields = ["scenario", "lang", "profile", "size", "width", "natural", "lines", "overflow", "verdict", "pretextLines", "pretextNatural"];
const res = { measuredAt: new Date().toISOString(), tz: "UTC（报告里换算为上海时间）", browser: ua.replace(/HeadlessChrome/, "Chromium(headless)"), base, cfg, fields, rows, fonts, ms: Date.now() - t0 };
fs.mkdirSync(new URL("../data/", import.meta.url), { recursive: true });
fs.writeFileSync(new URL("../data/measurements.json", import.meta.url), JSON.stringify(res));
const agree = rows.filter(r => r[9] != null && r[9] === r[6]).length;
const summary = { rows: rows.length, pretextLineAgree: agree, pretextComparable: rows.filter(r => r[9] != null).length, verdicts: rows.reduce((a, r) => (a[r[8]] = (a[r[8]] || 0) + 1, a), {}), fonts, ms: res.ms, browser: res.browser };
fs.writeFileSync(new URL("./t1_result.json", import.meta.url), JSON.stringify(summary, null, 1));
console.log(JSON.stringify(summary).slice(0, 3000));
