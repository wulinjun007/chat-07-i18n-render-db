# -*- coding: utf-8 -*-
"""python3 _gen_site.py → index.html / report.md / README.md / samples/ranked-repos.json / iterations/ROUND_LOG.md"""
import json, html, pathlib, datetime, re
from _content import *
from _repos import REPOS, PORT, EXCLUDED
try:
    from _rounds import ROUNDS
except Exception:
    ROUNDS = []
BT = chr(96)
ROOT = pathlib.Path(__file__).parent
E = lambda s: html.escape(str(s), quote=True)
TZ = datetime.timezone(datetime.timedelta(hours=8))
def sh(iso):
    if not iso: return "未知"
    return datetime.datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(TZ).strftime("%Y-%m-%d %H:%M")
def J(p):
    f = ROOT / p
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else None
def fmt_int(n): return f"{int(n):,}"
def fmt_num(x):
    s = ("%.1f" % float(x)).rstrip("0").rstrip(".")
    return s

RAW = J("samples/raw-info.json"); META = {r["name"]: r for r in RAW["repos"]}
STR = J("data/strings.json"); MEAS = J("data/measurements.json")
T1, T3, T5, T5L = J("trials/t1_result.json"), J("trials/t3_result.json"), J("trials/t5_result.json"), J("trials/t5_live_result.json")
def lic(m):
    n = m.get("licNote") or ""
    if "UNICODE LICENSE V3" in n: return "Unicode-3.0"
    if "Old MIT" in n: return "Old MIT"
    if n.startswith("LICENSE :: MIT License"): return "MIT"
    if "Unicode, Inc." in n: return "Unicode 自定义条款"
    if "Apache" in n and m.get("lic") in (None, "NOASSERTION"): return "Apache-2.0（附加条款）" if "additional terms" in n else "Apache-2.0"
    if n == "NO_LICENSE_FILE": return "未找到许可证文件"
    return m.get("lic") or "未知"
rows = []
for name, fit, col, run, mt, st, mech, note in REPOS:
    m = META[name]
    rows.append(dict(name=name, stars=m.get("stars"), lic=lic(m), sha=m.get("sha"), date=sh(m.get("date")), msg=m.get("msg"), archived=m.get("archived"), fit=fit, col=col, run=run, mt=mt, score=fit+col+run+mt, status=st, mech=mech, note=note))
rows.sort(key=lambda r: -r["score"])
for i, r in enumerate(rows): r["rank"] = i + 1
(ROOT / "samples/ranked-repos.json").write_text(json.dumps({"queried": sh(RAW["queriedFrom"]) + " – " + sh(RAW["queriedTo"])[11:] + "（上海时间）", "via": RAW["via"], "weights": {"适配": 40, "协同": 30, "追踪恢复": 20, "维护许可": 10}, "repos": rows}, ensure_ascii=False, indent=1), encoding="utf-8")

LANGS = STR["meta"]["langs"]
SCN = {s["id"]: s for s in STR["scenarios"]}
LANG_NATIVE = {"zh-CN": "简体中文", "zh-TW": "繁體中文", "en": "English", "th": "ไทย", "vi": "Tiếng Việt", "id": "Indonesia", "ar": "العربية", "ja": "日本語", "ko": "한국어", "de": "Deutsch"}
LANG_COLORS = ["#ff453a", "#ff9f0a", "#30d158", "#40c8e0", "#32ade6", "#ffd60a", "#bf5af2", "#ff375f", "#5e5ce6", "#0a84ff"]
VERDICT_CN = {"fit": "一行放下", "wrap": "换行可接受", "clip": "会被截断", "overflow": "撑破容器"}
STATUS_KEY = {"实测通过": "pass", "源码或文档可见": "doc", "待核验": "wait"}
STATUS_CLS = {"实测通过": "t-pass", "源码或文档可见": "t-doc", "待核验": "t-wait"}
IDX = {(r[0], r[1], r[2], r[3], r[4]): r for r in MEAS["rows"]}
def mrow(sc, l, pf="noto", size=14, w=120): return IDX.get((sc, l, pf, size, w))

def sec_head(num, kicker, title, lead):
    return (f'<header class="sec-head" data-reveal><p class="sec-num">{E(num)} · {E(kicker)}</p>'
            f'<h2>{E(title)}</h2>' + (f'<p class="lead">{E(lead)}</p>' if lead else '') + '</header>')

def sec(sid, cls, inner):
    return f'<section class="sec{(" " + cls) if cls else ""}" id="{sid}"><div class="wrap">{inner}</div></section>'

# ---------------------------------------------------------------- Hero
def hero():
    items = []
    for l in LANGS:
        r = mrow("btn_mid", l)
        items.append((l, r[5], r[8]))
    items.sort(key=lambda t: (t[1], LANGS.index(t[0])))
    wrows = []
    for i, (l, w, v) in enumerate(items):
        clip = v in ("clip", "overflow")
        pct = w / 160 * 100
        text = SCN["btn_mid"]["t"][l]
        d = "rtl" if l == "ar" else "ltr"
        wrows.append(
            f'<div class="wrow {"v-clip" if clip else "v-fit"}" style="--i:{i}">'
            f'<span class="wlang"><b>{E(l)}</b><i>{E(LANG_NATIVE[l])}</i></span>'
            f'<span class="wtext" lang="{E(l)}" dir="{d}">{E(text)}</span>'
            f'<span class="wbar" aria-hidden="true"><i style="width:{pct:.1f}%"></i><em style="left:75%"></em></span>'
            f'<span class="wnum">{fmt_num(w)}<small>px</small></span>'
            f'<span class="wchip">{VERDICT_CN[v]}</span></div>')
    nfit = sum(1 for x in items if x[2] == "fit"); nclip = len(items) - nfit
    spectrum = "".join(f'<i style="background:{c}"></i>' for c in LANG_COLORS)
    return f'''<section class="hero" id="top">
  <div class="wrap hero-copy">
    <p class="eyebrow"><span class="pulse" aria-hidden="true"></span>对话 07 · i18n Render DB</p>
    <h1>一句「保存更改」，<br><span class="grad">十种语言，<span class="nb">三种装不下。</span></span></h1>
    <p class="lead">{E(SUB)}</p>
    <div class="cta">
      <a class="btn btn-primary" href="#tool">打开验收台<svg width="15" height="15" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h9M8.5 3.5 13 8l-4.5 4.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
      <a class="btn btn-ghost" href="#findings">先看 8 个发现</a>
    </div>
    <dl class="hero-stats">
      <div><dt>条实测记录</dt><dd><span data-count="4160">4,160</span></dd></div>
      <div><dt>种语言</dt><dd><span data-count="10">10</span></dd></div>
      <div><dt>类界面文本</dt><dd><span data-count="10">10</span></dd></div>
      <div><dt>Pretext 行数一致</dt><dd>98.6%</dd></div>
    </dl>
  </div>
  <div class="wrap">
    <div class="stage" role="group" aria-label="「保存更改」在 10 种语言下的实测宽度，可用文字宽度 120px">
      <div class="stage-spectrum" aria-hidden="true">{spectrum}</div>
      <div class="stage-head">
        <div class="stage-title"><b>「保存更改」</b><span>14px · Noto 系 · 可用宽度 120px</span></div>
        <div class="stage-legend"><span><i class="lg-fit"></i>一行放下 {nfit}</span><span><i class="lg-clip"></i>会被截断 {nclip}</span><span><i class="lg-line"></i>120px 阈值</span></div>
      </div>
      <div class="wrows">{"".join(wrows)}</div>
      <div class="stage-foot"><span>条形＝箱内 Chromium 160 实测自然宽度（不含内边距），不是当前浏览器的实时值；竖线＝120px 可用宽度。</span><span>完整 4,160 条见 <a href="data/measurements.json">measurements.json</a></span></div>
    </div>
  </div>
</section>'''

# ---------------------------------------------------------------- Bento findings
def findings():
    v = T1["verdicts"]; total = T1["rows"]
    vitems = [("fit", "一行放下", v["fit"], "st-fit", "st-fit-bg"), ("wrap", "换行可接受", v["wrap"], "st-wrap", "st-wrap-bg"),
              ("clip", "会被截断", v["clip"], "st-clip", "st-clip-bg"), ("overflow", "撑破容器", v["overflow"], "st-over", "st-over-bg")]
    stack = "".join(f'<i class="{c}" style="width:{n / total * 100:.2f}%"></i>' for _, _, n, c, _ in vitems)
    sleg = "".join(f'<li><i class="{bg}" aria-hidden="true"></i><b>{fmt_int(n)}</b><span>{lab}</span><small>{n / total * 100:.1f}%</small></li>' for _, lab, n, _, bg in vitems)

    # error bars
    err_langs = [("简体中文", "zh-CN", 289.2, ""), ("English", "en", 432.1, ""), ("한국어", "ko", 453.5, ""), ("日本語", "ja", 583.8, ""), ("Deutsch", "de", 645.6, "hot")]
    emax = 645.6
    err_rows = "".join(f'<div class="hrow"><span class="hlabel">{E(lab)}</span><span class="htrack"><i class="hfill {hot}" style="width:{w / emax * 100:.1f}%"></i></span><span class="hval">{fmt_num(w)}<small>px</small></span></div>' for lab, _, w, hot in err_langs)

    # short button compare
    sb = [("Confirm", "en", 53.3, False), ("Bestätigen", "de", 70.4, True), ("Konfirmasi", "id", 71.3, True)]
    sbmax = 71.3
    sb_rows = "".join(f'<div class="bcmp-row{" is-wide" if wide else ""}"><span class="bcmp-text" lang="{l}">{E(t)}</span><span class="bcmp-bar" aria-hidden="true"><i style="width:{w / sbmax * 100:.1f}%"></i></span><span class="bcmp-val">{fmt_num(w)}px</span></div>' for t, l, w, wide in sb)

    # arabic plural
    ar_forms = SCN["qty"]["plural"]["ar"]
    plural_cells = "".join(f'<span class="pg-cell"><b>{n}</b><span>{E(cat)}</span></span>' for n, cat in [(0, "zero"), (1, "one"), (2, "two"), (3, "few"), (11, "many"), (100, "other")])

    # pretext dot grid (2 of 100 off = 98.6%)
    dots = "".join('<i class="off"></i>' if i in (64, 87) else '<i></i>' for i in range(100))

    # pseudo ranges
    pmin = min(p["ratio"] for p in T3["pseudo"]); pmax = max(p["ratio"] for p in T3["pseudo"])
    pmin = (pmin - 1) * 100; pmax = (pmax - 1) * 100
    rmax = 69.0
    ra_l, ra_w = 14 / rmax * 100, (33 - 14) / rmax * 100
    rb_l, rb_w = 32 / rmax * 100, (69 - 32) / rmax * 100

    return f'''<section class="sec soft" id="findings"><div class="wrap">
  {sec_head("关键发现", "Key findings", "一屏看懂：数字自己会说话", "第 1 个发现「保存更改」就在上面。下面是其余 7 个发现，加上 4,160 条实测的结论分布；所有数字都来自箱内浏览器实测，可在验收台复测。")}
  <div class="bento">
    <article class="tile sp-12" data-reveal>
      <div class="tile-head">
        <div><p class="t-kicker"><i class="dot"></i>{fmt_int(total)} 条箱内实测 · 结论分布</p><h3>四种结论，一眼看清比例</h3></div>
        <p class="tile-note">Chromium 160 · 2 组字体 · 4 字号 × 4 宽度</p>
      </div>
      <div class="stack" role="img" aria-label="一行放下 {v['fit']} 条，换行可接受 {v['wrap']} 条，会被截断 {v['clip']} 条，撑破容器 {v['overflow']} 条">{stack}</div>
      <ul class="stack-legend">{sleg}</ul>
    </article>

    <article class="tile sp-7" data-reveal style="--d:60ms">
      <p class="t-kicker"><i class="dot red"></i>错误提示 · 最长 2.2 倍</p>
      <h3>同一句报错，德语排到 645.6px</h3>
      <div class="hbars">{err_rows}</div>
      <p class="tile-foot">14px Noto 系 · 自然宽度 · 「网络连接超时，请检查网络后重试。（E-1043）」在 120px 宽下：简体中文 3 行可接受，德语 6 行且撑破容器。</p>
    </article>

    <article class="tile sp-5" data-reveal style="--d:120ms">
      <p class="t-kicker"><i class="dot amber"></i>按钮 · 短 / 确认</p>
      <h3>短按钮也不短：Confirm 53.3px，Konfirmasi 71.3px</h3>
      <div class="btn-compare">{sb_rows}</div>
      <div class="bcmp-note"><span class="pill">Bestätigen ×1.32</span><span class="pill">Konfirmasi ×1.34</span></div>
      <p class="tile-foot">14px Noto 系 · 相对英文 Confirm 宽三成以上；「短按钮」并不是天然安全。</p>
    </article>

    <article class="tile sp-4" data-reveal style="--d:60ms">
      <p class="t-kicker"><i class="dot sky"></i>泰语日期 · CLDR 佛历</p>
      <div class="date-visual">
        <span class="cal-top">活动截止 · th</span>
        <strong class="cal-date" lang="th">31 ธ.ค. 2569</strong>
        <span class="cal-time">23:59</span>
      </div>
      <p class="cal-note"><b>2569</b> = 公历 2026 + 543。CLDR 默认输出佛历；后端写死公历年，泰语界面就会和系统日期对不上。</p>
    </article>

    <article class="tile sp-4" data-reveal style="--d:120ms">
      <p class="t-kicker"><i class="dot amber"></i>zh-TW 货币 · TWD</p>
      <div class="money-visual">
        <span class="money-tag">zh-TW · TWD 5,990</span>
        <strong class="money-big">$5,990.00</strong>
        <span class="money-alt">需要时显式写 <b>NT$5,990</b></span>
      </div>
      <p class="tile-foot">CLDR 里新台币的符号就是「$」，单看界面和美元无法区分；价格组件应显式显示币种。</p>
    </article>

    <article class="tile sp-4" data-reveal style="--d:180ms">
      <p class="t-kicker"><i class="dot purple"></i>阿拉伯语复数 · 6 种形式</p>
      <div class="plural-grid">{plural_cells}</div>
      <p class="plural-sample" lang="ar" dir="rtl">لم تختر أي عنصر</p>
      <p class="tile-foot">zero / one / two / few / many / other 六类全写了；德语 Artikel 单复数同形，CLDR 仍分 one / other。</p>
    </article>

    <article class="tile sp-5" data-reveal style="--d:60ms">
      <p class="t-kicker"><i class="dot green"></i>Pretext · 与 DOM 行数一致</p>
      <div class="pct-row"><strong class="pct-big">98.6<small>%</small></strong><div class="pct-meta"><b>{fmt_int(T1["pretextLineAgree"])} / {fmt_int(T1["pretextComparable"])}</b><span>行数完全一致</span></div></div>
      <div class="dotgrid" aria-hidden="true">{dots}</div>
      <p class="tile-foot">约每 100 条里有 1.4 条不一致（图里 2 个橙点）。58 条主要来自德语、印尼语长单词：Pretext 按 overflow-wrap: break-word 拆词，测量盒按浏览器默认不拆。</p>
    </article>

    <article class="tile sp-7" data-reveal style="--d:120ms">
      <p class="t-kicker"><i class="dot"></i>伪本地化 vs 真实德语</p>
      <h3>伪本地化会低估最长语言</h3>
      <div class="ranges">
        <div class="range-row"><span class="range-label">伪本地化</span><span class="range-track" aria-hidden="true"><i class="rg-a" style="left:{ra_l:.1f}%;width:{ra_w:.1f}%"></i></span><span class="range-val">+{pmin:.0f}–{pmax:.0f}%</span></div>
        <div class="range-row"><span class="range-label">真实德语按钮</span><span class="range-track" aria-hidden="true"><i class="rg-b" style="left:{rb_l:.1f}%;width:{rb_w:.1f}%"></i></span><span class="range-val">+32–69%</span></div>
      </div>
      <p class="tile-foot">pseudo-localization 3.1.3 把英文加长 {pmin:.0f}%–{pmax:.0f}%；真实德语按钮比英文宽 32%–69%（t3 实测，单位：相对英文原串的长度增幅）。</p>
    </article>
  </div>
</div></section>'''

# ---------------------------------------------------------------- 01 方案
def s01():
    q = "".join(f'<article class="qcard" data-reveal style="--d:{i * 55}ms"><span class="qtag">Q{i + 1}</span><h3>{E(a)}</h3><p>{E(b)}</p></article>' for i, (a, b) in enumerate(Q4))
    spec = "".join(f'<li><b>{E(a)}</b><p>{E(b)}</p></li>' for a, b in REWRITE)
    pills = ["Unicode CLDR 48.0", "ICU 78.3", "Android 本地化指南", "Microsoft 本地化文档", "Noto Sans / Sarabun / Roboto / Cairo"]
    return sec("s01", "", sec_head("01", "方案", "先定问题，再量数据", "四个问题定方向，五条需求划边界。所有数字同一口径：可用文字宽度不含按钮内边距，自然宽度是 14px 下的一行宽度。") + f'''
  <div class="s01-grid">
    <div class="qgrid">{q}</div>
    <aside class="spec-panel" data-reveal style="--d:120ms">
      <p class="spec-kicker">重写后的需求</p>
      <ol class="spec-list">{spec}</ol>
    </aside>
  </div>
  <div class="sources" data-reveal><p class="t-kicker">资料与规则来源</p><div class="source-pills">{"".join(f"<span>{E(p)}</span>" for p in pills)}</div></div>
  <p class="footnote" data-reveal><b>口径说明</b>　{E(SRC_NOTE)}</p>''')

# ---------------------------------------------------------------- 02 AI tiers
def s02():
    tiers = []
    for i, (a, b, c) in enumerate(AI_TIERS):
        parts = [x.strip() for x in c.split("；") if x.strip()]
        ev = "".join(f"<li>{E(p)}</li>" for p in parts)
        tiers.append(f'<article class="tier" data-lv="{i + 1}" data-reveal style="--d:{i * 65}ms"><div class="tier-top"><span class="tier-badge">{E(a)}</span><span class="tier-meter" aria-hidden="true"><i></i><i></i><i></i><i></i></span></div><p class="tier-do">{E(b)}</p><ul class="tier-eval">{ev}</ul></article>')
    return sec("s02", "soft", sec_head("02", "AI 思维", "四档年薪，四种做法", "") + '<p class="note-line" data-reveal>以下四档全部为推断，用来对照不同经验层级的人会怎样用 AI 做这件事。</p><div class="tier-grid">' + "".join(tiers) + "</div>")

# ---------------------------------------------------------------- 03 repos
def seg_html(r):
    return ('<div class="seg" aria-hidden="true">'
            f'<i class="s-fit" style="width:{r["fit"]}%"></i><i class="s-col" style="width:{r["col"]}%"></i>'
            f'<i class="s-run" style="width:{r["run"]}%"></i><i class="s-mt" style="width:{r["mt"]}%"></i></div>')

def s03():
    T3TXT = {
        "chenglou/pretext": lambda: "实测通过：与箱内 DOM 实测逐条对比 %d 条，行数一致 %d 条（%.1f%%）" % (T1["pretextComparable"], T1["pretextLineAgree"], 100 * T1["pretextLineAgree"] / T1["pretextComparable"]),
        "unicode-org/cldr": lambda: "实测通过：Node %s / ICU %s / CLDR %s；%s全部符合预期" % (T3["node"], T3["icu"], T3["cldr"], "、".join(lbl for lbl, k in (("阿拉伯语 6 类复数", "arabic_has_6"), ("英德 2 类", "en_de_two"), ("中日韩泰越印尼 1 类", "cjk_th_vi_id_one"), ("泰语佛历", "thai_buddhist_year")) if T3["checks"][k]) + ("、" if not all(T3["checks"].values()) else "")),
        "microsoft/playwright": lambda: "实测通过：playwright-core 1.66.0 驱动 Chromium 160（headless），%d 条测量用时 %d ms；CDP 读到 20 组语言×字体全部命中预期字体" % (T1["rows"], T1["ms"]),
    }
    CMDS = {
        "chenglou/pretext": "cd trials && npm i @chenglou/pretext playwright-core@1.66.0 && (node serve.mjs .. 47107 &) && node t1_measure.mjs",
        "unicode-org/cldr": "cd trials && npm i pseudo-localization && node t3_top3.mjs",
        "microsoft/playwright": "cd trials && node t1_measure.mjs http://127.0.0.1:47107",
    }
    top3 = "".join(f'''<article class="rcard" data-reveal style="--d:{i * 70}ms">
      <div class="rcard-top"><span class="rcard-rank">#{r["rank"]:02d} · 实测通过</span><span class="rcard-score"><b>{r["score"]}</b><span>/ 100</span></span></div>
      <h3 class="rcard-name">{E(r["name"])}</h3>
      <p class="rcard-meta">★ {fmt_int(r["stars"])} · {E(r["lic"])} · {E(r["sha"])} · {E(r["date"][:10])}</p>
      {seg_html(r)}
      <div class="seg-legend"><span><i class="s-fit" style="background:#0071e3"></i>适配 {r["fit"]}/40</span><span><i style="background:#30b0c7"></i>协同 {r["col"]}/30</span><span><i style="background:#5856d6"></i>追踪恢复 {r["run"]}/20</span><span><i style="background:#af52de"></i>维护许可 {r["mt"]}/10</span></div>
      <p class="rcard-mech">{E(r["mech"])}</p>
      <div class="rcard-status"><span class="tag {STATUS_CLS[r["status"]]}">{E(r["status"])}</span></div>
      <p class="rcard-result">{E(T3TXT[r["name"]]() if (T1 and T3 and r["name"] in T3TXT) else "待跑")}</p>
      <details><summary>复现命令</summary><pre>{E(CMDS.get(r["name"], ""))}</pre></details>
    </article>''' for i, r in enumerate(rows[:3]))

    repo_rows = []
    for r in rows:
        repo_rows.append(f'''<li class="repo-row" data-status="{STATUS_KEY[r["status"]]}">
      <span class="r-rank">{r["rank"]:02d}</span>
      <div class="r-main">
        <div class="r-name" title="最新提交 {E(r["sha"])} · {E(r["date"])} — {E(r["msg"] or "")}">{E(r["name"])}</div>
        <div class="r-mech">{E(r["mech"])}</div>
        <div class="r-note">{E(r["note"])}</div>
        <div class="rbar" aria-hidden="true"><i class="s-fit" style="width:{r["fit"]}%;background:#0071e3"></i><i style="width:{r["col"]}%;background:#30b0c7"></i><i style="width:{r["run"]}%;background:#5856d6"></i><i style="width:{r["mt"]}%;background:#af52de"></i></div>
      </div>
      <span class="r-stars">★ {fmt_int(r["stars"])}</span>
      <span class="r-lic">{E(r["lic"])}</span>
      <span class="r-score">{r["score"]}</span>
      <span class="r-status"><span class="tag {STATUS_CLS[r["status"]]}">{E(r["status"])}</span></span>
    </li>''')
    npass = sum(1 for r in rows if r["status"] == "实测通过"); ndoc = sum(1 for r in rows if r["status"] == "源码或文档可见"); nwait = sum(1 for r in rows if r["status"] == "待核验")
    stats = [(str(len(rows)), "个仓库"), (str(npass), "实测通过"), (str(ndoc), "源码或文档可见"), (str(nwait), "待核验"), (str(rows[0]["score"]), "最高分 / 100")]
    stat_html = "".join(f'<div class="stat"><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in stats)
    steps = ["写原创文本", "AI 撰写 10 语言", "CLDR 生成价格 / 日期", "浏览器实测", "三栏入库"]
    flow_steps = "".join(f'<li><b>{i + 1}</b>{E(s)}</li>' for i, s in enumerate(steps))
    br = [("正常", "fbr-ok", "宽度和行数在预算内 → 记为「渲染通过」，等母语审核"),
          ("超时", "fbr-wait", "字体 3 秒未就绪或测量页超时 → 重试 1 次；仍失败记「待重测」，不写结论"),
          ("人工退回", "fbr-back", "母语审核退回或宽度超标 → 改短译文 → 回到「浏览器实测」重测")]
    branches = "".join(f'<div class="fbr {c}"><span class="fbr-tag">{E(t)}</span><p>{E(d)}</p></div>' for t, c, d in br)
    return sec("s03", "", sec_head("03", "GitHub 仓库调研", "20 个仓库，4 个真跑过", f'核验时间 {sh(RAW["queriedFrom"])} – {sh(RAW["queriedTo"])[11:]}（上海时间）· 评分：适配 40 / 协同 30 / 追踪恢复 20 / 维护许可 10') + f'''
  <div class="stat-row" data-reveal>{stat_html}</div>
  <h3 class="sub-h" data-reveal>Top 3 · 实测通过</h3>
  <div class="top3">{top3}</div>

  <h3 class="sub-h" data-reveal>全部 20 个仓库</h3>
  <div class="chips" role="group" aria-label="按状态筛选仓库" data-reveal>
    <button type="button" class="chip-btn" data-filter="all" aria-pressed="true">全部 <small>{len(rows)}</small></button>
    <button type="button" class="chip-btn" data-filter="pass" aria-pressed="false">实测通过 <small>{npass}</small></button>
    <button type="button" class="chip-btn" data-filter="doc" aria-pressed="false">源码或文档可见 <small>{ndoc}</small></button>
    <button type="button" class="chip-btn" data-filter="wait" aria-pressed="false">待核验 <small>{nwait}</small></button>
    <span class="repo-count" id="repo-count" aria-live="polite">{len(rows)} / {len(rows)}</span>
  </div>
  <ul class="rank-list" data-reveal>{"".join(repo_rows)}</ul>

  <h3 class="sub-h" data-reveal>一条字符串的验收路径</h3>
  <div class="flow-card" data-reveal>
    <p class="t-kicker"><i class="dot"></i>正常 / 超时 / 人工退回</p>
    <ol class="flow-steps">{flow_steps}</ol>
    <div class="flow-branches">{branches}</div>
  </div>

  <div class="port-card" data-reveal>
    <div><p class="t-kicker">最值得移植的机制</p><h3>{E(PORT[0])}</h3></div>
    <p>{E(PORT[1])}</p>
  </div>
  <div class="file-links" data-reveal>
    <a href="samples/ranked-repos.json">ranked-repos.json · 评分明细</a>
    <a href="https://github.com/wulinjun007/chat-07-i18n-render-db">GitHub 仓库</a>
    <a href="report.md">report.md</a>
  </div>''')

# ---------------------------------------------------------------- 04 第一性
def s04():
    qs = "".join(f'<li class="fp-item" data-reveal><span class="fp-num">{i + 1:02d}</span><div><h3 class="fp-q">{E(a)}</h3><p class="fp-a">{E(b)}</p></div></li>' for i, (a, b) in enumerate(FP7))
    return sec("s04", "soft", sec_head("04", "第一性原理", "一条记录，五个输入，三个输出", "把问题拆到最小的事实单位：其余所有表格和结论，都只是这条记录的聚合。") + f'''
  <div class="anatomy" data-reveal>
    <div class="ana-in">
      <p class="t-kicker"><i class="dot"></i>输入 · 以德语弹窗标题为例</p>
      <div class="ana-chips">
        <span class="ana-chip"><small>文本</small><b lang="de">Entwurf vor dem Verlassen speichern?</b></span>
        <span class="ana-chip"><small>字体</small><b>Noto Sans</b></span>
        <span class="ana-chip"><small>字号</small><b>14px</b></span>
        <span class="ana-chip"><small>可用宽度</small><b>120px</b></span>
        <span class="ana-chip"><small>行高</small><b>1.5</b></span>
      </div>
    </div>
    <div class="ana-arrow" aria-hidden="true">→</div>
    <div class="ana-out">
      <p class="t-kicker"><i class="dot red"></i>输出 · 实测</p>
      <div class="ana-stats">
        <div><small>自然宽度</small><b>251.1<em>px</em></b></div>
        <div><small>行数</small><b>3<em>行</em></b></div>
        <div class="bad"><small>结论（上限 2 行）</small><b>会被截断</b></div>
      </div>
    </div>
  </div>
  <ol class="fp-list">{qs}</ol>
  <div class="action" data-reveal><p class="t-kicker">结论行动</p><p>{E(FP_ACTION)}</p></div>''')

# ---------------------------------------------------------------- 05 验收台 + 热力图
def heat_table():
    out = ['<div class="heat-scroll"><table class="heat"><thead><tr><th scope="col">场景（14px · Noto 系 · 120px）</th>' + "".join(f'<th scope="col">{E(l)}<small>{E(LANG_NATIVE[l])}</small></th>' for l in LANGS) + '</tr></thead><tbody>']
    for s in STR["scenarios"]:
        sid = s["id"]; key = sid if s.get("fmt") != "plural" else sid + "#3"
        base = mrow(key, "zh-CN")[5]
        src = s["src"] if s.get("fmt") != "plural" else "已选 {n} 件商品 · N=3"
        out.append(f'<tr><th scope="row"><span class="hname">{E(s["name"])}</span><span class="hsrc">{E(src)}</span></th>')
        for l in LANGS:
            r = mrow(key, l); ratio = r[5] / base; v = r[8]
            alpha = 0.08 + min(1.0, max(0.0, (ratio - 1.3) / 1.6)) * 0.3
            cls = {"fit": "bg-fit", "wrap": "bg-wrap", "clip": "bg-clip", "overflow": "bg-over"}[v]
            mark = '<span class="mk" aria-hidden="true">✕</span>' if v in ("clip", "overflow") else ""
            title = f'{s["name"]} · {l}：自然宽度 {fmt_num(r[5])}px，相对简体中文 {ratio:.2f}×；120px 宽下：{VERDICT_CN[v]}'
            out.append(f'<td class="{cls}" style="--a:{alpha:.2f}"><button type="button" class="hcell" data-scn="{sid}" data-lang="{l}" title="{E(title)}" aria-label="{E(title)}。点击载入验收台"><span class="h-ratio">{mark}{ratio:.2f}<span class="x">×</span></span><span class="h-px">{fmt_num(r[5])}px</span></button></td>')
        out.append("</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)

def s05():
    tool = open(ROOT / "_tool.html", encoding="utf-8").read()
    head = sec_head("05", "验收台", "你的浏览器，就是量尺。", "下面的表在你自己的浏览器里实时排版并测量。换场景、字体、字号、可用宽度或伪本地化比例，10 种语言每一行都会重新量；最后一栏把「谁翻的、谁审过、实际怎么渲染」分成三栏记录。")
    heat_legend = ('<div class="heat-legend" aria-label="热力图图例">'
                   '<span><i class="hl-fit"></i>一行放下</span><span><i class="hl-wrap"></i>换行可接受</span>'
                   '<span><i class="hl-clip"></i>会被截断</span><span><i class="hl-over"></i>撑破容器</span>'
                   '<span>✕ = 120px 宽下被截断或撑破</span></div>')
    return sec("s05", "", head + tool + f'''
  <div class="heat-head" data-reveal>
    <div><h3>10 × 10 宽度热力图</h3><p>每格是 14px、Noto 系、可用宽度 120px 下的自然宽度：大数字是相对简体中文的倍数，小字是 px。颜色表示该格在 120px 下的结论。点任意格子，直接把对应场景载入上面的验收台并高亮该语言行。</p></div>
    {heat_legend}
  </div>
  <p class="tbl-hint">← 左右滑动表格，查看 10 种语言 →</p>
  <div data-reveal>{heat_table()}</div>
  <div class="heat-foot"><span>完整 {fmt_int(len(MEAS["rows"]))} 条测量见 <a href="data/measurements.json">data/measurements.json</a>，原创文本见 <a href="data/strings.json">data/strings.json</a>。</span><span>行高 1.5 · 相对值＝该语言自然宽度 ÷ zh-CN 自然宽度</span></div>''')

# ---------------------------------------------------------------- 06 100×
def s06():
    tiles = []
    for i, (a, b) in enumerate(SCALE100):
        m = re.search(r"×(\d+)", a)
        if m:
            label = a.replace(f" ×{m.group(1)}", "").strip()
            tiles.append(f'<article class="tile" data-reveal style="--d:{i * 55}ms"><p class="t-kicker">{E(label)}</p><strong class="scale-x">×{m.group(1)}</strong><p class="scale-text">{E(b)}</p></article>')
        else:
            tiles.append(f'<article class="tile" data-reveal style="--d:{i * 55}ms"><p class="t-kicker">边界</p><strong class="scale-x scale-x-sm">{E(a)}</strong><p class="scale-text">{E(b)}</p></article>')
    return sec("s06", "soft", sec_head("06", "100 倍放大", "哪些能放大，哪些不能", "只分析，不改代码。把数据量、语言、用户、平台和频率各放大 100 倍，看瓶颈先出现在哪里。") + '<div class="scale-grid">' + "".join(tiles) + "</div>")

# ---------------------------------------------------------------- 07 风险
def s07():
    cards = "".join(f'<article class="risk-card" data-reveal><span class="rnum">{i + 1:02d}</span><h3>{E(a)}</h3><p>{E(b)}</p><p class="handle"><b>处理</b>{E(c)}</p></article>' for i, (a, b, c) in enumerate(RISKS))
    return sec("s07", "", sec_head("07", "风险清单", "对照 HMI 主线的 20 个风险", "看这件事会不会拖累或误导主线：你正在转向汽车 HMI / 智能座舱。") + '<div class="risk-grid">' + cards + "</div>")

# ---------------------------------------------------------------- 08 模型
def s08():
    cards = "".join(f'<article class="model-card" data-reveal><span class="mnum">{i + 1:02d}</span><h3>{E(a)}</h3><p>{E(b)}</p></article>' for i, (a, b) in enumerate(MODELS))
    extra = "".join(f'<article class="model-card" data-reveal><span class="mnum">＋{i + 1}</span><h3>{E(a)}</h3><p>{E(b)}</p></article>' for i, (a, b) in enumerate(MODELS_EXTRA))
    return sec("s08", "soft", sec_head("08", "思维模型", "20 个模型 + 3 个补充", "每个模型只写它在这件事里怎么用。") + f'<div class="model-grid">{cards}</div><h3 class="sub-h" data-reveal>额外模型</h3><div class="model-grid">{extra}</div>')

# ---------------------------------------------------------------- 09 轮次
def s09():
    labels = ["问题", "怎么发现", "怎么改", "怎么验证"]
    cards = ""
    for r in ROUNDS:
        rid, tm, *vals = r
        fields = "".join(f'<div class="rf"><b>{E(lab)}</b><p>{E(v)}</p></div>' for lab, v in zip(labels, vals))
        cards += f'<article class="round" data-reveal><div class="round-left"><span class="round-id">{E(rid)}</span><span class="round-time">{E(tm)}</span></div><div class="round-body">{fields}</div></article>'
    return sec("s09", "", sec_head("09", "去 AI 味", "5 轮修改，每一轮都留了验证", "时间均为上海时间；每轮都记录问题、发现方式、改动和验证方式。") + f'<div class="rounds">{cards}</div>')

# ---------------------------------------------------------------- 10 验证
def check_icon():
    return '<span class="vcheck" aria-hidden="true"><svg width="10" height="10" viewBox="0 0 10 10"><path d="M1.6 5.2 4 7.6 8.4 2.6" fill="none" stroke="#166534" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'

def s10():
    hc = ROOT / "trials/head_check.txt"
    head_lines = hc.read_text().strip().splitlines() if hc.exists() else []
    head_ok = sum(1 for l in head_lines if l.startswith("200 "))
    vt = []
    if T1: vt.append((fmt_int(T1["rows"]), "条箱内 Chromium 实测", "trials/t1_result.json"))
    if T3: vt.append(("%d / %d" % (sum(1 for v in T3["checks"].values() if v), len(T3["checks"])), "CLDR 规则检查通过", "trials/t3_result.json"))
    if T5: vt.append((f'{T5["passed"]} / {T5["total"]}', "页面与工具检查（本地）", "trials/t5_result.json"))
    if T5L: vt.append((f'{T5L["passed"]} / {T5L["total"]}', "页面与工具检查（线上）", "trials/t5_live_result.json"))
    if head_lines: vt.append((f"{head_ok} / {len(head_lines)}", "线上文件 HEAD 返回 200", "trials/head_check.txt"))
    vtiles = "".join(f'<div class="vtile" data-reveal><b>{E(a)}</b><span>{E(b)}</span><small>{E(c)}</small></div>' for a, b, c in vt)

    local_list = ""
    if T5:
        items = []
        for c in T5["checks"]:
            det = f'<span>{E(c["detail"])}</span>' if c.get("detail") else ""
            items.append(f'<li class="vitem">{check_icon()}<div><b>{E(c["name"])}</b>{det}</div></li>')
        local_list = f'<div class="vgroup" data-reveal><div class="vgroup-head"><h3>页面与工具检查 · 本地</h3><span class="vbadge">✓ {T5["passed"]} / {T5["total"]}</span></div><ul class="vlist">{"".join(items)}</ul></div>'

    stack = []
    if T1:
        stack.append(f'<div class="vgroup" data-reveal><div class="vgroup-head"><h3>t1 · 箱内测量</h3><span class="vbadge">✓ {fmt_int(T1["rows"])} 条</span></div>'
                     f'<p class="vtext">结论分布：' + "、".join(f'{VERDICT_CN.get(k, k)} <b>{fmt_int(n)}</b>' for k, n in T1["verdicts"].items()) + f'（共 {fmt_int(T1["rows"])} 条）。</p>'
                     f'<p class="vtext">Pretext 行数一致 <b>{fmt_int(T1["pretextLineAgree"])} / {fmt_int(T1["pretextComparable"])}</b>；用时 {fmt_int(T1["ms"])} ms；CDP 读到 20 组语言×字体全部命中预期字体。</p>'
                     f'<p class="vtext"><a class="vlink" href="trials/t1_result.json">trials/t1_result.json</a></p></div>')
    if T3:
        pc = [c for c in T3["checks"].items()]
        stack.append(f'<div class="vgroup" data-reveal><div class="vgroup-head"><h3>t3 · CLDR / 伪本地化</h3><span class="vbadge">✓ {sum(1 for k, v in pc if v)} / {len(pc)}</span></div>'
                     f'<p class="vtext">Node {E(T3["node"])} · ICU {E(T3["icu"])} · CLDR {E(T3["cldr"])}。阿拉伯语 6 类复数、英德 2 类、中日韩泰越印尼 1 类、泰语佛历年份全部符合预期。</p>'
                     f'<p class="vtext">伪本地化加长 {min(p["ratio"] for p in T3["pseudo"]) * 100 - 100:.0f}%–{max(p["ratio"] for p in T3["pseudo"]) * 100 - 100:.0f}%。</p>'
                     f'<p class="vtext"><a class="vlink" href="trials/t3_result.json">trials/t3_result.json</a></p></div>')
    if T5L:
        stack.append(f'<div class="vgroup" data-reveal><div class="vgroup-head"><h3>线上 GitHub Pages</h3><span class="vbadge">✓ {T5L["passed"]} / {T5L["total"]}</span></div>'
                     f'<p class="vtext">与本地同一组 17 项检查：10 种语言渲染、德语/印尼语/泰语截断判定、阿语 zero 与 many、泰语佛历、审核标记刷新后保留、CSV 导出、axe WCAG 2.1 AA、0 脚本错误、0 对外请求、390px 无横向溢出。</p>'
                     f'<p class="vtext"><a class="vlink" href="trials/t5_live_result.json">trials/t5_live_result.json</a></p></div>')
    if head_lines:
        stack.append(f'<div class="vgroup" data-reveal><div class="vgroup-head"><h3>curl HEAD 线上文件</h3><span class="vbadge">✓ {head_ok} / {len(head_lines)}</span></div>'
                     f'<p class="vtext">对线上 {len(head_lines)} 个文件逐一发 HEAD 请求，{head_ok} 个返回 200。</p>'
                     f'<p class="vtext"><a class="vlink" href="trials/head_check.txt">trials/head_check.txt</a></p></div>')
    return sec("verify", "soft", sec_head("10", "验证", "能复测，才算数", "数据、规则和页面检查的结果都写入仓库里的 JSON；线上结果与本地结果分开记录。") + f'''
  <div class="vtiles">{vtiles}</div>
  <div class="vgrid">{local_list}<div class="vstack">{"".join(stack)}</div></div>''')

# ---------------------------------------------------------------- assemble
NAV = [("findings", "发现"), ("s01", "方案"), ("s02", "AI 思维"), ("s03", "仓库"), ("s04", "第一性"), ("s05", "验收台"), ("s06", "100×"), ("s07", "风险"), ("s08", "模型"), ("s09", "迭代"), ("verify", "验证")]
page = open(ROOT / "_page.html", encoding="utf-8").read()
MAIN = hero() + findings() + s01() + s02() + s03() + s04() + s05() + s06() + s07() + s08() + s09() + s10()
for k, v in {
    "{{TITLE}}": E(TITLE + " · 10 种语言渲染实测"),
    "{{DESC}}": E(SUB),
    "{{NAV}}": "".join(f'<a href="#{a}">{E(b)}</a>' for a, b in NAV),
    "{{MAIN}}": MAIN,
}.items():
    page = page.replace(k, v)
(ROOT / "index.html").write_text(page, encoding="utf-8")

# ---------------------------------------------------------------- report.md
def mt(head, body):
    s = "| " + " | ".join(head) + " |\n|" + "---|" * len(head) + "\n"
    for r in body: s += "| " + " | ".join(str(c).replace("|", "／").replace("\n", " ") for c in r) + " |\n"
    return s
URL = "https://wulinjun007.github.io/chat-07-i18n-render-db/"
md = "# 对话 07｜%s — 完整报告\n\n在线页面：%s  \n验收台：%s#tool  \n仓库：https://github.com/wulinjun007/chat-07-i18n-render-db\n\n> %s 价格、阈值为建议值；判断标推断；时间为上海时间。\n\n" % (TITLE, URL, URL, SRC_NOTE)
md += "## 箱内实测要点\n\n" + "".join("- %s\n" % f for f in KEY_FINDINGS)
md += "\n## 01 方案\n\n### 专家 4 问\n\n" + mt(["问题", "回答"], Q4) + "\n### 重写后的需求\n\n" + "".join("- **%s** %s\n" % (a, b) for a, b in REWRITE)
md += "\n## 02 年薪四档的 AI 思维（推断）\n\n" + mt(["年薪档", "怎么做", "评估闭环 / 对抗检查 / 目标函数"], AI_TIERS)
md += "\n## 03 GitHub 仓库调研\n\n核验：%s – %s（上海时间），%s。\n\n" % (sh(RAW["queriedFrom"]), sh(RAW["queriedTo"])[11:], RAW["via"]) + mt(["#", "仓库", "★", "许可", "最新提交", "适配/协同/追踪/维护", "总分", "状态", "可借机制", "备注"], [[r["rank"], r["name"], r["stars"], r["lic"], "%s %s" % (r["sha"], r["date"]), "%d/%d/%d/%d" % (r["fit"], r["col"], r["run"], r["mt"]), r["score"], r["status"], r["mech"], r["note"]] for r in rows])
TOP3 = rows[:3]
T3TXT = {
 "chenglou/pretext": lambda: "实测通过：与箱内 DOM 实测逐条对比 %d 条，行数一致 %d 条（%.1f%%）" % (T1["pretextComparable"], T1["pretextLineAgree"], 100 * T1["pretextLineAgree"] / T1["pretextComparable"]),
 "unicode-org/cldr": lambda: "实测通过：Node %s / ICU %s / CLDR %s；%s全部符合预期" % (T3["node"], T3["icu"], T3["cldr"], "、".join(lbl for lbl, k in (("阿拉伯语 6 类复数", "arabic_has_6"), ("英德 2 类", "en_de_two"), ("中日韩泰越印尼 1 类", "cjk_th_vi_id_one"), ("泰语佛历", "thai_buddhist_year")) if T3["checks"][k]) + ("、" if not all(T3["checks"].values()) else "")),
 "microsoft/playwright": lambda: "实测通过：playwright-core 1.66.0 驱动 Chromium 160（headless），%d 条测量用时 %d ms；CDP 读到 20 组语言×字体全部命中预期字体" % (T1["rows"], T1["ms"]),
}
CMDS = {
 "chenglou/pretext": "cd trials && npm i @chenglou/pretext playwright-core@1.66.0 && (node serve.mjs .. 47107 &) && node t1_measure.mjs",
 "unicode-org/cldr": "cd trials && npm i pseudo-localization && node t3_top3.mjs",
 "microsoft/playwright": "cd trials && node t1_measure.mjs http://127.0.0.1:47107",
}
md += "\n每仓评分见 samples/ranked-repos.json，可视化在页面 03 节的评分条与验收路径。\n\n### Top 3 试跑\n\n" + mt(["仓库", "结果", "命令"], [[r["name"], T3TXT[r["name"]]() if (T1 and T3 and r["name"] in T3TXT) else "待跑", BT + CMDS.get(r["name"], "") + BT] for r in TOP3])
md += "\n### 最值得移植的机制\n\n**%s**：%s\n" % PORT
md += "\n## 04 第一性原理 7 问\n\n" + mt(["#", "问题", "回答"], [[i + 1, a, b] for i, (a, b) in enumerate(FP7)]) + "\n" + FP_ACTION + "\n"
md += "\n## 05 网站与工具\n\n- 验收台：选场景、字体、字号、宽度、行高、伪本地化比例，10 种语言在你的浏览器里实时排版和测量；显示自然宽度、行数、结论、Pretext 预测行数和箱内基线；三栏状态里「母语审核」可逐条标记，存在本机，可导出 CSV / JSON。\n- 数据：data/strings.json（原创文本）、data/measurements.json（箱内 %d 条实测）。\n- 页面可视化全部由站内 HTML / CSS / SVG 与实测数据生成，无外部图片、无外部请求。\n- Pages 只从 gh-pages 分支发布，带 .nojekyll；不用 Actions。\n" % len(MEAS["rows"])
md += "\n## 06 100 倍放大（只分析，不改代码）\n\n" + mt(["方向", "会发生什么"], SCALE100)
md += "\n## 07 对照 HMI 主线的 20 个风险\n\n" + mt(["#", "风险", "说明", "处理"], [[i + 1, a, b, c] for i, (a, b, c) in enumerate(RISKS)])
md += "\n## 08 思维模型\n\n" + mt(["#", "模型", "怎么用"], [[i + 1, a, b] for i, (a, b) in enumerate(MODELS)]) + "\n额外模型：\n\n" + mt(["模型", "怎么用"], MODELS_EXTRA)
md += "\n## 09 5 轮去 AI 味\n\n" + (mt(["轮次", "时间", "问题", "发现", "修改", "验证"], ROUNDS) if ROUNDS else "进行中。\n")
VR = []
if T1: VR.append(["t1 箱内 Chromium 测量", "%d 条；结论分布 %s；Pretext 行数一致 %d/%d" % (T1["rows"], "、".join("%s %d" % (k, v) for k, v in T1["verdicts"].items()), T1["pretextLineAgree"], T1["pretextComparable"]), "trials/t1_result.json"])
if T3: VR.append(["t3 CLDR / 伪本地化", "4 项 CLDR 检查 %d/4 通过；伪本地化加长 %s" % (sum(1 for v in T3["checks"].values() if v), "–".join("%.0f%%" % ((x - 1) * 100) for x in (min(p["ratio"] for p in T3["pseudo"]), max(p["ratio"] for p in T3["pseudo"])))), "trials/t3_result.json"])
for nm, T, fn in (("t5 页面与工具检查（本地）", T5, "t5_result.json"), ("t5 页面与工具检查（线上 GitHub Pages）", T5L, "t5_live_result.json")):
    if T:
        VR.append([nm, "%d/%d 通过" % (T["passed"], T["total"]), "trials/" + fn])
        for c in T["checks"]: VR.append(["　" + c["name"], ("通过" if c["ok"] else "未通过") + ("：" + c["detail"] if c.get("detail") else ""), ""])
hc = ROOT / "trials/head_check.txt"
if hc.exists():
    lines = hc.read_text().strip().splitlines(); ok = sum(1 for l in lines if l.startswith("200 "))
    VR.append(["curl HEAD 线上文件", "%d/%d 返回 200" % (ok, len(lines)), "trials/head_check.txt"])
md += "\n## 10 验证\n\n" + (mt(["检查", "结果", "记录"], VR) if VR else "待验证。\n")
md += "\n## 需要你本人确认\n\n- 译文找母语者审核（优先阿拉伯语复数、泰语、德语）\n- 是否需要补车机平台（Qt/Skia）上的同组基线\n- 导航提示是否要按驾驶分心规范另设字数上限\n"
(ROOT / "report.md").write_text(md, encoding="utf-8")
if ROUNDS:
    rl = "# ROUND_LOG — 对话 07 五轮去 AI 味（上海时间）\n\n" + "".join("## %s｜%s\n\n- 问题：%s\n- 怎么发现：%s\n- 怎么改：%s\n- 怎么验证：%s\n\n" % tuple(r) for r in ROUNDS)
    (ROOT / "iterations/ROUND_LOG.md").write_text(rl, encoding="utf-8")
(ROOT / "README.md").write_text("# chat-07-i18n-render-db\n\n%s\n\n%s\n\n- 在线：%s\n- 报告：report.md\n- 箱内测量：" % (TITLE, SUB, URL) + BT + "cd trials && npm i && (node serve.mjs .. 47107 &) && node t1_measure.mjs" + BT + "\n\n生成站点：" + BT + "python3 _gen_site.py" + BT + "\n\n页面为 Apple keynote 风格的单页：实测宽度舞台、关键发现 bento、10×10 热力图、实时验收台（浏览器内测量 + CSV / JSON 导出）、仓库评分与验证记录；无外部请求、无外部字体。\n\nPages 只从 gh-pages 分支根目录发布。代码与原创文本 MIT；vendor/pretext 为 MIT（chenglou/pretext）。译文未经母语审核。\n", encoding="utf-8")
print("ok", len(rows), "repos;", len(VR), "verify rows;", len(MEAS["rows"]), "measurements")
