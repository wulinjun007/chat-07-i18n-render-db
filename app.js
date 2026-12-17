/* 验收台：在你自己的浏览器里实测 10 种语言 */
(function () {
  var S = window.STRINGS, C = window.I18NCore, $ = function (s) { return document.querySelector(s); };
  var KEY = "i18n-review-v1", DB = null, PT = null, last = [];
  var review = {}; try { review = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { review = {}; }
  var el = { scn: $("#t-scn"), n: $("#t-n"), nWrap: $("#t-n-wrap"), pf: $("#t-pf"), custom: $("#t-custom"), size: $("#t-size"), width: $("#t-width"), lh: $("#t-lh"), pseudo: $("#t-pseudo"), out: $("#t-out"), sum: $("#t-sum"), sizeV: $("#t-size-v"), widthV: $("#t-width-v"), who: $("#t-who") };
  S.scenarios.forEach(function (s) { var o = document.createElement("option"); o.value = s.id; o.textContent = s.name + "（" + s.src + "）"; el.scn.appendChild(o); });
  Object.keys(C.PROFILES).forEach(function (k) { var o = document.createElement("option"); o.value = k; o.textContent = C.PROFILES[k].label; el.pf.appendChild(o); });
  var oc = document.createElement("option"); oc.value = "custom"; oc.textContent = "自己填字体名"; el.pf.appendChild(oc);
  el.scn.value = "btn_mid"; el.width.value = 120; el.size.value = 14;
  fetch("data/measurements.json").then(function (r) { return r.json(); }).then(function (j) { DB = j; run(); }).catch(function () { DB = null; });
  import("./vendor/pretext/layout.js").then(function (m) { PT = m; run(); }).catch(function () { PT = null; });
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function font(l) { var p = el.pf.value; if (p === "custom") return (el.custom.value.trim() ? JSON.stringify(el.custom.value.trim()) + ", " : "") + "sans-serif"; return C.PROFILES[p].stack(l); }
  function baseline(id, l) {
    if (!DB) return null;
    var pf = el.pf.value === "alt" ? "alt" : "noto";
    var size = +el.size.value, w = +el.width.value, best = null, bd = 1e9;
    for (var i = 0; i < DB.rows.length; i++) { var r = DB.rows[i]; if (r[0] !== id || r[1] !== l || r[2] !== pf) continue; var d = Math.abs(r[3] - size) * 40 + Math.abs(r[4] - w); if (d < bd) { bd = d; best = r; } }
    return best ? { ref: el.pf.value !== pf, exact: bd === 0, size: best[3], width: best[4], natural: best[5], lines: best[6], verdict: best[8] } : null;
  }
  function run() {
    var scn = S.scenarios.filter(function (s) { return s.id === el.scn.value; })[0];
    el.nWrap.hidden = scn.fmt !== "plural";
    el.custom.hidden = el.pf.value !== "custom";
    el.sizeV.textContent = el.size.value + "px"; el.widthV.textContent = el.width.value + "px";
    var n = Math.max(0, Math.min(1000000, parseInt(el.n.value, 10) || 0));
    var id = scn.fmt === "plural" ? scn.id + "#" + n : scn.id;
    var size = +el.size.value, w = +el.width.value, lh = +el.lh.value, pct = +el.pseudo.value;
    var cnt = { fit: 0, wrap: 0, clip: 0, overflow: 0 }, widest = null;
    last = [];
    var html = S.meta.langs.map(function (l) {
      var rt = C.resolveText(S, scn, l, n), text = C.pseudo(rt.text, pct), f = font(l), d = C.dir(l);
      var m = C.measure(document, { text: text, font: f, size: size, width: w, lh: lh, dir: d, lang: l, maxLines: scn.maxLines });
      cnt[m.verdict]++; if (!widest || m.natural > widest.natural) widest = { l: l, natural: m.natural };
      var pt = null; if (PT) { try { pt = PT.layout(PT.prepare(text, size + "px " + f), w, size * lh).lineCount; } catch (e) { pt = null; } }
      var b = pct ? null : baseline(scn.fmt === "plural" ? (DB && DB.rows.some(function (r) { return r[0] === id; }) ? id : scn.id + "#3") : id, l);
      var rv = review[scn.id + "|" + l] || { state: "未审" };
      last.push({ scenario: id, lang: l, text: text, font: f, size: size, width: w, lineHeight: lh, pseudo: pct, natural: m.natural, lines: m.lines, overflow: m.overflow, verdict: m.verdict, pretextLines: pt, plural: rt.cat || "", review: rv.state, reviewer: rv.by || "", baseline: b ? (b.natural + "px/" + b.lines + "行@" + b.size + "px," + b.width + "px") : "" });
      var cap = scn.maxLines === 1 ? "white-space:nowrap;" : "";
      return '<tr class="v-' + m.verdict + '" data-lang="' + l + '">' +
        '<th scope="row"><span class="lg">' + esc(l) + '</span><small>' + esc(C.LANG_NAME[l]) + (rt.cat ? ' · 复数类别 ' + rt.cat : '') + '</small></th>' +
        '<td class="pv"><div class="frame" style="width:' + w + 'px"><div class="txt" dir="' + d + '" lang="' + l + '" style="' + cap + 'font-family:' + esc(f) + ';font-size:' + size + 'px;line-height:' + lh + ';max-height:' + (scn.maxLines * size * lh + 1) + 'px">' + esc(text) + '</div></div></td>' +
        '<td class="num">' + m.natural + '</td><td class="num">' + m.lines + '</td>' +
        '<td><span class="chip c-' + m.verdict + '">' + C.VERDICT[m.verdict] + '</span></td>' +
        '<td class="num">' + (pt == null ? "—" : pt + (pt !== m.lines ? ' <em title="与本机实测行数不同">≠</em>' : '')) + '</td>' +
        '<td class="base">' + (b ? (b.natural + 'px · ' + b.lines + ' 行' + (b.exact && !b.ref ? '' : '<br><small>' + (b.ref ? 'Noto 参考' : '') + (b.exact ? '' : ' 最近档 ' + b.size + '/' + b.width) + '</small>')) : '—') + '</td>' +
        '<td class="st"><span class="s s-mt" title="译文来源：本站执行者撰写，属机器/AI 翻译一类">AI 译</span><button type="button" class="s s-rv r-' + (rv.state === "通过" ? "ok" : rv.state === "退回" ? "back" : "none") + '" data-k="' + scn.id + "|" + l + '" aria-label="母语审核状态，点击切换">' + rv.state + (rv.by ? ' · ' + esc(rv.by) : '') + '</button><span class="s s-rd" title="渲染结果：本机浏览器实测">本机测</span></td></tr>';
    }).join("");
    el.out.innerHTML = html;
    el.sum.innerHTML =
      '<span class="sum-item s-fit"><i></i><b>' + cnt.fit + '</b>一行放下</span>' +
      '<span class="sum-item s-wrap"><i></i><b>' + cnt.wrap + '</b>换行可接受</span>' +
      '<span class="sum-item s-clip"><i></i><b>' + cnt.clip + '</b>会被截断</span>' +
      '<span class="sum-item s-over"><i></i><b>' + cnt.overflow + '</b>撑破容器</span>' +
      '<span class="sum-wide">最宽 <b>' + widest.l + ' · ' + widest.natural + 'px</b></span>';
  }
  el.out.addEventListener("click", function (e) {
    var b = e.target.closest("button[data-k]"); if (!b) return;
    var k = b.getAttribute("data-k"), cur = (review[k] || {}).state || "未审", nx = { "未审": "通过", "通过": "退回", "退回": "未审" }[cur];
    if (nx === "未审") delete review[k]; else review[k] = { state: nx, by: el.who.value.trim().slice(0, 12), at: new Date().toISOString() };
    try { localStorage.setItem(KEY, JSON.stringify(review)); } catch (x) {}
    run();
  });
  ["input", "change"].forEach(function (ev) { [el.scn, el.n, el.pf, el.custom, el.size, el.width, el.lh, el.pseudo].forEach(function (x) { x.addEventListener(ev, run); }); });
  function dl(name, text, type) { var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([text], { type: type })); a.download = name; document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500); }
  $("#t-csv").addEventListener("click", function () {
    var cols = ["scenario", "lang", "text", "font", "size", "width", "lineHeight", "pseudo", "natural", "lines", "overflow", "verdict", "pretextLines", "plural", "review", "reviewer", "baseline"];
    var q = function (v) { v = v == null ? "" : String(v); return /[",\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; };
    var csv = "\ufeff# 本机实测 " + new Date().toISOString() + " · " + navigator.userAgent + "\n" + cols.join(",") + "\n" + last.map(function (r) { return cols.map(function (c) { return q(r[c]); }).join(","); }).join("\n");
    dl("i18n-check-" + el.scn.value + ".csv", csv, "text/csv;charset=utf-8");
  });
  $("#t-rv").addEventListener("click", function () { dl("i18n-review.json", JSON.stringify({ exportedAt: new Date().toISOString(), review: review }, null, 1), "application/json"); });
  $("#t-clear").addEventListener("click", function () { if (!Object.keys(review).length) return; review = {}; try { localStorage.removeItem(KEY); } catch (x) {} run(); });
  window.__run = run; window.__last = function () { return last; };
  run();
})();
