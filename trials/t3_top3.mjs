// t3：Top 3 仓库实测（pretext 的结果在 t1 里；这里跑 CLDR/ICU 和 pseudo-localization）
import fs from "node:fs"; import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
const S = JSON.parse(fs.readFileSync(new URL("../data/strings.json", import.meta.url)));
const out = { at: new Date().toISOString(), node: process.version, icu: process.versions.icu, cldr: process.versions.cldr };
// 1) CLDR（经 Node 内置 ICU）：复数类别 + 价格/日期格式
out.cldr_plural = Object.fromEntries(S.meta.langs.map(l => [l, { cats: new Intl.PluralRules(l).resolvedOptions().pluralCategories, sample: Object.fromEntries([0,1,2,3,11,100].map(n => [n, new Intl.PluralRules(l).select(n)])) }]));
out.cldr_price = Object.fromEntries(S.meta.langs.map(l => { const c = S.meta.currency[l]; return [l, new Intl.NumberFormat(l, { style: "currency", currency: c[0] }).format(c[1])]; }));
out.cldr_date = Object.fromEntries(S.meta.langs.map(l => [l, new Intl.DateTimeFormat(l, { dateStyle: "medium", timeStyle: "short", timeZone: "Asia/Shanghai" }).format(new Date(S.meta.deadline))]));
out.checks = { arabic_has_6: out.cldr_plural.ar.cats.length === 6, en_de_two: ["en","de"].every(l => out.cldr_plural[l].cats.length === 2), cjk_th_vi_id_one: ["zh-CN","zh-TW","ja","ko","th","vi","id"].every(l => out.cldr_plural[l].cats.length === 1), thai_buddhist_year: /2569/.test(out.cldr_date.th) };
// 2) pseudo-localization：用英文源串生成伪译文，看加长比例
const pl = await import("pseudo-localization");
out.pseudo_api = Object.keys(pl);
const en = S.scenarios.filter(s => !s.fmt).map(s => [s.id, s.t.en]);
out.pseudo = en.map(([id, t]) => { const p = (pl.pseudoLocalizeString || pl.localize)(t); return { id, en: t, pseudo: p, ratio: Math.round(Array.from(p).length / Array.from(t).length * 100) / 100 }; });
out.pseudo_bidi = (pl.pseudoLocalizeString || pl.localize)(S.scenarios[1].t.en, { strategy: "bidi" });
fs.writeFileSync(new URL("./t3_result.json", import.meta.url), JSON.stringify(out, null, 1));
console.log(JSON.stringify({ checks: out.checks, api: out.pseudo_api, pseudo: out.pseudo.slice(0, 3), bidi: out.pseudo_bidi }));
