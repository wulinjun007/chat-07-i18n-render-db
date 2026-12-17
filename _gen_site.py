# -*- coding: utf-8 -*-
"""python3 _gen_site.py → index.html / report.md / media/*.svg / samples/*.json / iterations/ROUND_LOG.md / README.md"""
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

BG, PANEL, INK, DIM, Y, CY, G, M, R = "#151412", "#1f1d1a", "#ece6d8", "#a79f90", "#e8c547", "#3fb8c4", "#5daa5b", "#c2417f", "#d8452f"
SANS = "PingFang SC, Hiragino Sans GB, Microsoft YaHei, Noto Sans CJK SC, sans-serif"
MONO = "Menlo, Consolas, Liberation Mono, monospace"
def wrap(t, n):
    out, cur, w = [], "", 0.0
    for tk in re.findall(r"[A-Za-z0-9_.\-/+:()×@#%]+ ?|.", t):
        tw = sum(0.55 if ord(c) < 128 else 1 for c in tk)
        if w + tw > n and cur: out.append(cur.rstrip()); cur, w = "", 0.0
        cur += tk; w += tw
    if cur: out.append(cur.rstrip())
    return out
STC = {"实测通过": G, "实测受限": R, "官方演示可见": CY, "源码或文档可见": DIM, "待核验": M}
def repo_svg(r):
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 300" role="img" aria-label="%s：%d 分，%s">' % (E(r["name"]), r["score"], E(r["status"])),
         '<rect width="560" height="300" fill="%s"/>' % BG]
    cols = ["#c9c9c9", Y, CY, G, M, R, "#2b4e8c"]
    for i, c in enumerate(cols): o.append('<rect x="%d" y="0" width="80" height="8" fill="%s"/>' % (i * 80, c))
    o.append('<text x="20" y="48" font-family="%s" font-size="30" font-weight="700" fill="%s">#%02d</text>' % (MONO, Y, r["rank"]))
    o.append('<text x="92" y="38" font-family="%s" font-size="18" font-weight="700" fill="%s">%s</text>' % (MONO, INK, E(r["name"])))
    o.append('<text x="92" y="60" font-family="%s" font-size="13" fill="%s">★ %s · %s · %s · %s</text>' % (MONO, DIM, r["stars"], E(r["lic"]), r["sha"], r["date"][:10]))
    for i, (lab, v, mx, c) in enumerate([("适配", r["fit"], 40, Y), ("协同", r["col"], 30, CY), ("追踪恢复", r["run"], 20, G), ("维护许可", r["mt"], 10, M)]):
        y = 84 + i * 26
        o.append('<text x="20" y="%d" font-family="%s" font-size="13" fill="%s">%s</text>' % (y + 13, SANS, INK, lab))
        o.append('<rect x="100" y="%d" width="300" height="16" fill="%s"/>' % (y, PANEL))
        o.append('<rect x="100" y="%d" width="%.1f" height="16" fill="%s"/>' % (y, 300 * v / mx, c))
        o.append('<text x="410" y="%d" font-family="%s" font-size="13" fill="%s">%d/%d</text>' % (y + 13, MONO, INK, v, mx))
    o.append('<text x="540" y="140" text-anchor="end" font-family="%s" font-size="40" font-weight="700" fill="%s">%d</text>' % (MONO, Y, r["score"]))
    o.append('<text x="540" y="160" text-anchor="end" font-family="%s" font-size="12" fill="%s">总分 / 100</text>' % (SANS, DIM))
    o.append('<rect x="20" y="194" width="%d" height="22" fill="none" stroke="%s"/>' % (len(r["status"]) * 14 + 16, STC[r["status"]]))
    o.append('<text x="28" y="210" font-family="%s" font-size="13" font-weight="700" fill="%s">%s</text>' % (SANS, STC[r["status"]], E(r["status"])))
    for j, ln in enumerate(wrap("可借机制：" + r["mech"], 36)[:3]):
        o.append('<text x="20" y="%d" font-family="%s" font-size="13.5" fill="%s">%s</text>' % (240 + j * 20, SANS, INK, E(ln)))
    o.append("</svg>")
    return "".join(o)
(ROOT / "media/repos").mkdir(parents=True, exist_ok=True)
for r in rows: (ROOT / ("media/repos/%02d.svg" % r["rank"])).write_text(repo_svg(r), encoding="utf-8")
def branches_svg(title, steps, br):
    W, H = 900, 330
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img" aria-label="%s">' % (W, H, E(title)), '<rect width="%d" height="%d" fill="%s"/>' % (W, H, BG)]
    o.append('<text x="24" y="36" font-family="%s" font-size="18" font-weight="700" fill="%s">%s</text>' % (SANS, INK, E(title)))
    x = 24
    for s in steps:
        o.append('<rect x="%d" y="60" width="150" height="46" fill="%s" stroke="%s"/>' % (x, PANEL, DIM))
        for j, ln in enumerate(wrap(s, 10)[:2]): o.append('<text x="%d" y="%d" text-anchor="middle" font-family="%s" font-size="13" fill="%s">%s</text>' % (x + 75, 80 + j * 17, SANS, INK, E(ln)))
        x += 170
    sx = 24 + 170 * (len(steps) - 1) + 75
    for i, (lab, col, txt) in enumerate(br):
        y = 140 + i * 62
        o.append('<path d="M%d 106 L%d %d L%d %d" fill="none" stroke="%s" stroke-width="2"/>' % (sx, sx, y + 20, sx + 40, y + 20, col))
        o.append('<rect x="%d" y="%d" width="86" height="40" fill="%s"/>' % (sx + 40, y, col))
        o.append('<text x="%d" y="%d" text-anchor="middle" font-family="%s" font-size="15" font-weight="700" fill="#151412">%s</text>' % (sx + 83, y + 26, SANS, E(lab)))
        for j, ln in enumerate(wrap(txt, 26)[:2]): o.append('<text x="%d" y="%d" font-family="%s" font-size="13" fill="%s">%s</text>' % (sx + 138, y + 16 + j * 18, SANS, INK, E(ln)))
    o.append("</svg>")
    return "".join(o)
BR_STEPS = ["写原创文本", "AI 撰写 10 语言", "CLDR 生成价格/日期", "浏览器实测", "三栏入库"]
BR = [("正常", G, "宽度和行数在预算内 → 记为「渲染通过」，等母语审核"), ("超时", Y, "字体 3 秒未就绪或测量页超时 → 重试 1 次；仍失败记「待重测」，不写结论"), ("人工退回", R, "母语审核退回或宽度超标 → 改短译文 → 回到「浏览器实测」重测")]
(ROOT / "media/branches.svg").write_text(branches_svg("一条字符串的验收路径：正常 / 超时 / 人工退回", BR_STEPS, BR), encoding="utf-8")

LANGS = STR["meta"]["langs"]
def nat(sc, l, pf="noto", size=14, w=120):
    for r in MEAS["rows"]:
        if r[0] == sc and r[1] == l and r[2] == pf and r[3] == size and r[4] == w: return r
scs = [s["id"] if s.get("fmt") != "plural" else s["id"] + "#3" for s in STR["scenarios"]]
names = {(s["id"] if s.get("fmt") != "plural" else s["id"] + "#3"): s["name"] for s in STR["scenarios"]}
def heat():
    h = ['<div class="tbl"><table class="heat"><thead><tr><th>场景（14px · Noto 系）</th>' + "".join("<th>%s</th>" % E(l) for l in LANGS) + "</tr></thead><tbody>"]
    for sc in scs:
        base = nat(sc, "zh-CN")[5]
        h.append("<tr><th>%s</th>" % E(names[sc]))
        for l in LANGS:
            r = nat(sc, l); ratio = r[5] / base
            a = min(1, max(0, (ratio - 1) / 1.6))
            col = "rgba(216,69,47,%.2f)" % (0.10 + a * 0.45) if ratio > 1.05 else "rgba(93,170,91,.16)"
            mark = " ✕" if r[8] in ("clip", "overflow") else ""
            h.append('<td style="background:%s" title="%s：%spx，%.2f×，120px 宽下：%s">%s<br><small>%.2f×%s</small></td>' % (col, l, r[5], ratio, r[8], r[5], ratio, mark))
        h.append("</tr>")
    h.append("</tbody></table></div>")
    return "".join(h)

def tag(st):
    c = {"实测通过": "t-pass", "实测受限": "t-lim", "官方演示可见": "t-demo", "源码或文档可见": "t-doc", "待核验": "t-wait"}[st]
    return '<span class="tag %s">%s</span>' % (c, E(st))
def tbl(head, body):
    return '<div class="tbl"><table><thead><tr>' + "".join("<th>%s</th>" % E(h) for h in head) + "</tr></thead><tbody>" + "".join("<tr>" + "".join("<td>%s</td>" % c for c in row) + "</tr>" for row in body) + "</tbody></table></div>"
def sec(n, title, body, sid=None):
    return '<section class="sec" id="%s"><div class="wrap"><div class="sh"><b>%s</b><h2>%s</h2></div>%s</div></section>' % (sid or "s" + n, n, E(title), body)

TOP3 = rows[:3]
T3TXT = {
 "chenglou/pretext": lambda: "实测通过：与箱内 DOM 实测逐条对比 %d 条，行数一致 %d 条（%.1f%%）" % (T1["pretextComparable"], T1["pretextLineAgree"], 100 * T1["pretextLineAgree"] / T1["pretextComparable"]),
 "unicode-org/cldr": lambda: "实测通过：Node %s / ICU %s / CLDR %s；阿拉伯语 6 类复数=%s，英德 2 类=%s，中日韩泰越印尼 1 类=%s，泰语佛历=%s" % (T3["node"], T3["icu"], T3["cldr"], *["是" if T3["checks"][k] else "否" for k in ("arabic_has_6", "en_de_two", "cjk_th_vi_id_one", "thai_buddhist_year")]),
 "microsoft/playwright": lambda: "实测通过：playwright-core 1.66.0 驱动 Chromium 160（headless），%d 条测量用时 %d ms；CDP 读到 20 组语言×字体全部命中预期字体" % (T1["rows"], T1["ms"]),
}
CMDS = {
 "chenglou/pretext": "cd trials && npm i @chenglou/pretext playwright-core@1.66.0 && (node serve.mjs .. 47107 &) && node t1_measure.mjs",
 "unicode-org/cldr": "cd trials && npm i pseudo-localization && node t3_top3.mjs",
 "microsoft/playwright": "cd trials && node t1_measure.mjs http://127.0.0.1:47107",
}
p_rows = [[str(r["rank"]), "<b>%s</b><br><small>%s</small>" % (E(r["name"]), E(r["msg"] or "")), '<span class="num">%s</span>' % r["stars"], E(r["lic"]), "%s<br><small>%s</small>" % (r["sha"], r["date"]), "%d / %d / %d / %d" % (r["fit"], r["col"], r["run"], r["mt"]), "<b>%d</b>" % r["score"], tag(r["status"]), E(r["mech"]), E(r["note"])] for r in rows]

finds = "".join("<li>%s</li>" % E(f) for f in KEY_FINDINGS)
s1 = "<h3>专家 4 问</h3>" + tbl(["问题", "回答"], [[E(a), E(b)] for a, b in Q4]) + "<h3>重写后的需求</h3>" + tbl(["", "内容"], [["<b>%s</b>" % E(a), E(b)] for a, b in REWRITE]) + '<p class="note">' + E(SRC_NOTE) + "</p>"
s2 = '<p class="note">以下四档全部为推断，用来对照不同经验层级的人会怎样用 AI 做这件事。</p>' + tbl(["年薪档（推断）", "怎么做", "评估闭环 / 对抗检查 / 目标函数"], [["<b>%s</b>" % E(a), E(b), E(c)] for a, b, c in AI_TIERS])
s3 = ("<p>核验时间：%s – %s（上海时间）。%s。打分：适配 40 / 协同 30 / 追踪恢复 20 / 维护许可 10。</p>" % (sh(RAW["queriedFrom"]), sh(RAW["queriedTo"])[11:], E(RAW["via"]))
      + tbl(["#", "仓库 / 最新提交说明", "★", "许可", "最新提交", "分项", "总分", "状态", "可借机制", "备注"], p_rows)
      + "<h3>每仓一张图</h3><div class=\"repos\">" + "".join('<img loading="lazy" src="media/repos/%02d.svg" alt="%s 评分卡" width="560" height="300">' % (r["rank"], E(r["name"])) for r in rows) + "</div>"
      + '<h3>三分支：正常 / 超时 / 人工退回</h3><figure><img src="media/branches.svg" alt="一条字符串从撰写到入库的三种走向" width="900" height="330"></figure>'
      + "<h3>Top 3 试跑</h3>" + tbl(["仓库", "结果", "可复制命令"], [["<b>%s</b>" % E(r["name"]), E(T3TXT[r["name"]]()) if r["name"] in T3TXT and T1 and T3 else "待跑", "<code>%s</code>" % E(CMDS.get(r["name"], ""))] for r in TOP3])
      + "<h3>最值得移植的机制</h3><p><b>%s</b>：%s</p>" % (E(PORT[0]), E(PORT[1])))
s4 = tbl(["#", "问题", "回答"], [[str(i + 1), "<b>%s</b>" % E(a), E(b)] for i, (a, b) in enumerate(FP7)]) + '<p class="note">' + E(FP_ACTION) + "</p>"
TOOL = open(ROOT / "_tool.html", encoding="utf-8").read()
s5 = (TOOL + "<h3>数据库一览：各语言相对简体中文的宽度</h3><p>每格是 14px、Noto 系字体下的一行自然宽度，下面是相对 zh-CN 的倍数；✕ 表示放进 120px 宽的容器会被截断或撑破。完整 %d 条见 <a href=\"data/measurements.json\">data/measurements.json</a>，原创文本见 <a href=\"data/strings.json\">data/strings.json</a>。</p>" % len(MEAS["rows"]) + heat()
      + '<figure style="margin-top:28px;max-width:760px"><img src="media/hmi-ai.svg" alt="车机屏幕上德语长标签被省略号截断的示意图" width="1248" height="832" loading="lazy"><figcaption><span class="ai">AI 生成</span>示意：车机设置弹窗里德语长标签被截断。不是实拍，也不是本站测量结果。</figcaption></figure>'
      + "<h3>文件</h3><ul><li><a href=\"report.md\">report.md</a>：完整报告</li><li><a href=\"iterations/ROUND_LOG.md\">iterations/ROUND_LOG.md</a>：5 轮修改记录</li><li><a href=\"samples/ranked-repos.json\">samples/ranked-repos.json</a>：仓库评分</li><li><a href=\"https://github.com/wulinjun007/chat-07-i18n-render-db\">GitHub 仓库</a></li></ul>")
s6 = '<p class="note">只分析，不改代码。</p>' + tbl(["放大方向", "会发生什么"], [["<b>%s</b>" % E(a), E(b)] for a, b in SCALE100])
s7 = "<p>对照主线：你正在转向汽车 HMI / 智能座舱。下面 20 条看这件事会不会拖累或误导主线。</p>" + tbl(["#", "风险", "说明", "处理"], [[str(i + 1), "<b>%s</b>" % E(a), E(b), E(c)] for i, (a, b, c) in enumerate(RISKS)])
s8 = tbl(["#", "模型", "在这里怎么用"], [[str(i + 1), "<b>%s</b>" % E(a), E(b)] for i, (a, b) in enumerate(MODELS)]) + "<h3>额外模型</h3>" + tbl(["模型", "在这里怎么用"], [["<b>%s</b>" % E(a), E(b)] for a, b in MODELS_EXTRA])
s9 = tbl(["轮次", "时间（上海）", "问题", "怎么发现", "怎么改", "怎么验证"], [[E(c) for c in r] for r in ROUNDS]) if ROUNDS else "<p>进行中。</p>"
def vrows():
    out = []
    if T1: out.append(["t1 箱内 Chromium 测量", "%d 条；结论分布 %s；Pretext 行数一致 %d/%d" % (T1["rows"], "、".join("%s %d" % (k, v) for k, v in T1["verdicts"].items()), T1["pretextLineAgree"], T1["pretextComparable"]), "trials/t1_result.json"])
    if T3: out.append(["t3 CLDR / 伪本地化", "4 项 CLDR 检查 %d/4 通过；伪本地化加长 %s" % (sum(1 for v in T3["checks"].values() if v), "–".join("%.0f%%" % ((x - 1) * 100) for x in (min(p["ratio"] for p in T3["pseudo"]), max(p["ratio"] for p in T3["pseudo"])))), "trials/t3_result.json"])
    for nm, T, fn in (("t5 页面与工具检查（本地）", T5, "t5_result.json"), ("t5 页面与工具检查（线上 GitHub Pages）", T5L, "t5_live_result.json")):
        if T:
            out.append([nm, "%d/%d 通过" % (T["passed"], T["total"]), "trials/" + fn])
            for c in T["checks"]: out.append(["　" + c["name"], ("通过" if c["ok"] else "未通过") + ("：" + c["detail"] if c.get("detail") else ""), ""])
    hc = ROOT / "trials/head_check.txt"
    if hc.exists():
        lines = hc.read_text().strip().splitlines(); ok = sum(1 for l in lines if l.startswith("200 "))
        out.append(["curl HEAD 线上文件", "%d/%d 返回 200" % (ok, len(lines)), "trials/head_check.txt"])
    return out
VR = vrows()
s10 = tbl(["检查", "结果", "记录"], [[E(a), E(b), E(c)] for a, b, c in VR]) if VR else "<p>待验证。</p>"

page = open(ROOT / "_page.html", encoding="utf-8").read()
NAV = [("s01", "01 方案"), ("s02", "02 AI 思维"), ("s03", "03 仓库"), ("s04", "04 第一性"), ("tool", "05 验收台"), ("s06", "06 100×"), ("s07", "07 风险"), ("s08", "08 模型"), ("s09", "09 去 AI 味"), ("verify", "10 验证")]
body = sec("01", "方案：专家 4 问与重写需求", s1) + sec("02", "年薪四档的 AI 思维（推断）", s2) + sec("03", "GitHub 仓库调研（20 个）", s3) + sec("04", "第一性原理 7 问", s4) + sec("05", "网站与工具：多语言渲染验收台", s5, "s05") + sec("06", "100 倍放大（只分析）", s6) + sec("07", "对照 HMI 主线的 20 个风险", s7) + sec("08", "20 个思维模型 + 额外模型", s8) + sec("09", "5 轮去 AI 味", s9) + sec("10", "验证", s10, "verify")
for k, v in {"{{TITLE}}": E(TITLE), "{{SUB}}": E(SUB), "{{NAV}}": "".join('<a href="#%s">%s</a>' % (a, E(b)) for a, b in NAV), "{{FINDS}}": finds, "{{BODY}}": body}.items(): page = page.replace(k, v)
(ROOT / "index.html").write_text(page, encoding="utf-8")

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
md += "\n每仓评分卡：media/repos/01.svg – %02d.svg；三分支图：media/branches.svg（正常 / 超时 / 人工退回）。\n\n### Top 3 试跑\n\n" % len(rows) + mt(["仓库", "结果", "命令"], [[r["name"], T3TXT[r["name"]]() if (T1 and T3 and r["name"] in T3TXT) else "待跑", BT + CMDS.get(r["name"], "") + BT] for r in TOP3])
md += "\n### 最值得移植的机制\n\n**%s**：%s\n" % PORT
md += "\n## 04 第一性原理 7 问\n\n" + mt(["#", "问题", "回答"], [[i + 1, a, b] for i, (a, b) in enumerate(FP7)]) + "\n" + FP_ACTION + "\n"
md += "\n## 05 网站与工具\n\n- 验收台：选场景、字体、字号、宽度、行高、伪本地化比例，10 种语言在你的浏览器里实时排版和测量；显示自然宽度、行数、结论、Pretext 预测行数和箱内基线；三栏状态里「母语审核」可逐条标记，存在本机，可导出 CSV / JSON。\n- 数据：data/strings.json（原创文本）、data/measurements.json（箱内 %d 条实测）。\n- 插图 2 张，均标「AI 生成」：media/hero-ai.svg、media/hmi-ai.svg。\n- Pages 只从 gh-pages 分支发布，带 .nojekyll；不用 Actions。\n" % len(MEAS["rows"])
md += "\n## 06 100 倍放大（只分析，不改代码）\n\n" + mt(["方向", "会发生什么"], SCALE100)
md += "\n## 07 对照 HMI 主线的 20 个风险\n\n" + mt(["#", "风险", "说明", "处理"], [[i + 1, a, b, c] for i, (a, b, c) in enumerate(RISKS)])
md += "\n## 08 思维模型\n\n" + mt(["#", "模型", "怎么用"], [[i + 1, a, b] for i, (a, b) in enumerate(MODELS)]) + "\n额外模型：\n\n" + mt(["模型", "怎么用"], MODELS_EXTRA)
md += "\n## 09 5 轮去 AI 味\n\n" + (mt(["轮次", "时间", "问题", "发现", "修改", "验证"], ROUNDS) if ROUNDS else "进行中。\n")
md += "\n## 10 验证\n\n" + (mt(["检查", "结果", "记录"], VR) if VR else "待验证。\n")
md += "\n## 需要你本人确认\n\n- 译文找母语者审核（优先阿拉伯语复数、泰语、德语）\n- 是否需要补车机平台（Qt/Skia）上的同组基线\n- 导航提示是否要按驾驶分心规范另设字数上限\n"
(ROOT / "report.md").write_text(md, encoding="utf-8")
if ROUNDS:
    rl = "# ROUND_LOG — 对话 07 五轮去 AI 味（上海时间）\n\n" + "".join("## %s｜%s\n\n- 问题：%s\n- 怎么发现：%s\n- 怎么改：%s\n- 怎么验证：%s\n\n" % tuple(r) for r in ROUNDS)
    (ROOT / "iterations/ROUND_LOG.md").write_text(rl, encoding="utf-8")
(ROOT / "README.md").write_text("# chat-07-i18n-render-db\n\n%s\n\n%s\n\n- 在线：%s\n- 报告：report.md\n- 箱内测量：" % (TITLE, SUB, URL) + BT + "cd trials && npm i && (node serve.mjs .. 47107 &) && node t1_measure.mjs" + BT + "\n\nPages 只从 gh-pages 分支根目录发布。代码与原创文本 MIT；vendor/pretext 为 MIT（chenglou/pretext）。译文未经母语审核。\n", encoding="utf-8")
print("ok", len(rows), "repos;", len(VR), "verify rows")
