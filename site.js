/* 站点交互：导航、滚动节奏、数字递增、仓库筛选、热力图联动 */
(function () {
  var doc = document, root = doc.documentElement;
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, c) { return (c || doc).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || doc).querySelectorAll(s)); };

  /* 移动端菜单 */
  var nav = $("#nav"), toggle = $("#nav-toggle");
  if (nav && toggle) {
    var setMenu = function (open) {
      nav.classList.toggle("open", open);
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.setAttribute("aria-label", open ? "关闭菜单" : "打开菜单");
    };
    toggle.addEventListener("click", function () { setMenu(!nav.classList.contains("open")); });
    $$(".nav-links a").forEach(function (a) { a.addEventListener("click", function () { setMenu(false); }); });
    doc.addEventListener("keydown", function (e) { if (e.key === "Escape" && nav.classList.contains("open")) { setMenu(false); toggle.focus(); } });
    window.addEventListener("resize", function () { if (window.innerWidth > 980) setMenu(false); });
  }

  /* 顶部进度条 + 回到顶部 */
  var bar = $("#progress-bar"), topBtn = $("#to-top");
  var ticking = false;
  function onScroll() {
    ticking = false;
    var h = root.scrollHeight - window.innerHeight;
    var y = window.pageYOffset || root.scrollTop || 0;
    if (bar) bar.style.transform = "scaleX(" + (h > 0 ? Math.min(1, Math.max(0, y / h)) : 0) + ")";
    if (topBtn) { var show = y > 760; topBtn.hidden = !show; topBtn.classList.toggle("show", show); }
  }
  window.addEventListener("scroll", function () { if (!ticking) { ticking = true; window.requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();
  if (topBtn) topBtn.addEventListener("click", function () { window.scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" }); });

  /* 滚动进入视口：渐显 */
  var reveals = $$("[data-reveal]");
  if (reduce || !("IntersectionObserver" in window)) {
    reveals.forEach(function (el) { el.classList.add("in"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -6% 0px" });
    reveals.forEach(function (el) { io.observe(el); });
  }

  /* 数字递增 */
  function animateCount(el) {
    var target = parseFloat(el.getAttribute("data-count"));
    if (!isFinite(target)) return;
    var finalText = el.textContent;
    if (reduce || target <= 0) { el.textContent = finalText; return; }
    var start = null, dur = 1000, fmt = function (v) { return Math.round(v).toLocaleString("en-US"); };
    function step(ts) {
      if (start === null) start = ts;
      var p = Math.min(1, (ts - start) / dur);
      var eased = 1 - Math.pow(1 - p, 4);
      el.textContent = fmt(target * eased);
      if (p < 1) window.requestAnimationFrame(step); else el.textContent = finalText;
    }
    window.requestAnimationFrame(step);
  }
  var counters = $$("[data-count]");
  if (counters.length) {
    if (reduce || !("IntersectionObserver" in window)) { /* keep static text */ }
    else {
      var cio = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) { if (en.isIntersecting) { animateCount(en.target); cio.unobserve(en.target); } });
      }, { threshold: 0.5 });
      counters.forEach(function (el) { cio.observe(el); });
    }
  }

  /* 导航高亮当前章节 */
  if ("IntersectionObserver" in window) {
    var links = $$(".nav-links a[href^='#']");
    var map = {};
    links.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });
    var sections = Object.keys(map).map(function (id) { return doc.getElementById(id); }).filter(Boolean);
    if (sections.length) {
      var spy = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (!en.isIntersecting) return;
          links.forEach(function (a) { a.removeAttribute("aria-current"); });
          var a = map[en.target.id];
          if (a) a.setAttribute("aria-current", "true");
        });
      }, { rootMargin: "-42% 0px -52% 0px", threshold: 0 });
      sections.forEach(function (s) { spy.observe(s); });
      window.addEventListener("scroll", function () {
        if (sections.length && (window.pageYOffset || root.scrollTop || 0) < sections[0].offsetTop - 320) {
          links.forEach(function (a) { a.removeAttribute("aria-current"); });
        }
      }, { passive: true });
    }
  }

  /* 仓库列表筛选 */
  var chips = $$("[data-filter]");
  if (chips.length) {
    var rows = $$(".repo-row"), countEl = $("#repo-count");
    chips.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var f = btn.getAttribute("data-filter");
        chips.forEach(function (b) { b.setAttribute("aria-pressed", b === btn ? "true" : "false"); });
        var n = 0;
        rows.forEach(function (row) {
          var show = f === "all" || row.getAttribute("data-status") === f;
          row.hidden = !show; if (show) n++;
        });
        if (countEl) countEl.textContent = n + " / " + rows.length;
      });
    });
  }

  /* 热力图 → 验收台联动 */
  doc.addEventListener("click", function (e) {
    var cell = e.target.closest ? e.target.closest(".hcell") : null;
    if (!cell) return;
    var scn = cell.getAttribute("data-scn"), lang = cell.getAttribute("data-lang");
    var sel = $("#t-scn"), tool = $("#tool");
    if (!sel) return;
    sel.value = scn;
    sel.dispatchEvent(new Event("change", { bubbles: true }));
    if (tool) tool.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
    var row = doc.querySelector('#t-out tr[data-lang="' + lang + '"]');
    if (row) {
      row.classList.remove("flash");
      void row.offsetWidth;
      row.classList.add("flash");
      window.setTimeout(function () { row.classList.remove("flash"); }, 2100);
    }
  });
})();
