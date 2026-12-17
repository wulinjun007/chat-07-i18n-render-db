/* 多语言渲染验收台 · 共享核心（工具页和箱内 Playwright 测量共用同一份逻辑） */
(function (g) {
  var PROFILES = {
    system: { label: "系统默认字体", stack: function () { return 'system-ui, -apple-system, "PingFang SC", "Hiragino Sans", "Microsoft YaHei", "Segoe UI", "Noto Sans", sans-serif'; } },
    noto: { label: "Noto 系（箱内基线）", stack: function (l) {
      return ({ "zh-CN": '"Noto Sans CJK SC"', "zh-TW": '"Noto Sans CJK TC"', ja: '"Noto Sans CJK JP"', ko: '"Noto Sans CJK KR"', th: '"Sarabun"', ar: '"Noto Sans Arabic"' }[l] || '"Noto Sans"') + ', sans-serif'; } },
    alt: { label: "替代字体组（箱内对照）", stack: function (l) {
      return ({ "zh-CN": '"Noto Serif CJK SC"', "zh-TW": '"Noto Serif CJK TC"', ja: '"Noto Serif CJK JP"', ko: '"NanumGothic"', th: '"Kanit"', ar: '"Cairo"' }[l] || '"Roboto"') + ', sans-serif'; } }
  };
  var LANG_NAME = { "zh-CN": "简体中文", "zh-TW": "繁體中文", en: "English", th: "ไทย 泰语", vi: "Tiếng Việt 越南语", id: "Bahasa Indonesia 印尼语", ar: "العربية 阿拉伯语", ja: "日本語", ko: "한국어", de: "Deutsch 德语" };
  function dir(l) { return l === "ar" ? "rtl" : "ltr"; }
  function resolveText(S, scn, l, n) {
    if (n == null) n = 3;
    if (scn.fmt === "plural") {
      var forms = scn.plural[l], cat = new Intl.PluralRules(l).select(n);
      var tpl = forms[cat] || forms.other;
      return { text: tpl.replace("{n}", new Intl.NumberFormat(l).format(n)), cat: cat, cats: new Intl.PluralRules(l).resolvedOptions().pluralCategories.slice() };
    }
    var t = scn.t[l];
    if (scn.fmt === "price") { var c = S.meta.currency[l]; t = t.replace("{p}", new Intl.NumberFormat(l, { style: "currency", currency: c[0] }).format(c[1])); }
    if (scn.fmt === "date") t = t.replace("{d}", new Intl.DateTimeFormat(l, { dateStyle: "medium", timeStyle: "short", timeZone: "Asia/Shanghai" }).format(new Date(S.meta.deadline)));
    return { text: t };
  }
  // 伪本地化：按百分比加长，首尾加括号，便于在还没有译文时先测宽度
  function pseudo(text, pct) {
    if (!pct) return text;
    var add = Math.ceil(Array.from(text).length * pct / 100);
    var pad = ""; for (var i = 0; i < add; i++) pad += (i % 4 === 3 ? " " : "~");
    return "[" + text + pad.trim() + "]";
  }
  // 在真实 DOM 里测：自然宽度、给定宽度下的行数、是否有单词撑破容器、结论
  function measure(doc, o) {
    var host = doc.createElement("div");
    host.style.cssText = "position:absolute;left:-9999px;top:0;visibility:hidden";
    var one = doc.createElement("span");
    one.style.cssText = "white-space:nowrap;display:inline-block";
    var box = doc.createElement("div");
    box.style.cssText = "white-space:normal;overflow:hidden;box-sizing:content-box";
    [one, box].forEach(function (e) { e.style.fontFamily = o.font; e.style.fontSize = o.size + "px"; e.style.lineHeight = o.lh; e.dir = o.dir; e.lang = o.lang; e.textContent = o.text; });
    box.style.width = o.width + "px";
    host.appendChild(one); host.appendChild(box); doc.body.appendChild(host);
    var natural = one.getBoundingClientRect().width;
    var lhPx = o.size * o.lh;
    var h = box.getBoundingClientRect().height;
    var lines = Math.max(1, Math.round(h / lhPx));
    var overflow = box.scrollWidth > box.clientWidth + 0.5;
    doc.body.removeChild(host);
    var verdict;
    if (natural <= o.width + 0.5) verdict = "fit";
    else if (o.maxLines === 1) verdict = "clip";
    else if (overflow) verdict = "overflow";
    else if (lines > o.maxLines) verdict = "clip";
    else verdict = "wrap";
    return { natural: Math.round(natural * 10) / 10, lines: lines, height: Math.round(h), overflow: overflow, verdict: verdict };
  }
  var VERDICT = { fit: "一行放下", wrap: "换行可接受", clip: "会被截断", overflow: "撑破容器" };
  g.I18NCore = { PROFILES: PROFILES, LANG_NAME: LANG_NAME, dir: dir, resolveText: resolveText, pseudo: pseudo, measure: measure, VERDICT: VERDICT };
})(typeof window !== "undefined" ? window : globalThis);
