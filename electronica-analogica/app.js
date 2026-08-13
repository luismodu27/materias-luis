(function () {
  "use strict";

  var chapters = window.__CHAPTERS__ || [];
  var index = window.__INDEX__ || [];
  var ids = chapters.map(function (c) { return c.id; });
  var labelOf = {};
  chapters.forEach(function (c) { labelOf[c.id] = c.label; });

  var root = document.documentElement;
  var content = document.getElementById("contenido");
  var sidebar = document.getElementById("sidebar");
  var scrim = document.getElementById("scrim");
  var title = document.getElementById("topbar-title");
  var q = document.getElementById("q");
  var results = document.getElementById("results");

  /* ------------------------------------------------------------ tema */

  function store(key, value) {
    try { localStorage.setItem(key, value); } catch (e) { /* sandbox */ }
  }
  function read(key) {
    try { return localStorage.getItem(key); } catch (e) { return null; }
  }

  var saved = read("ea-theme");
  if (saved === "dark" || saved === "light") root.setAttribute("data-theme", saved);

  document.getElementById("theme").addEventListener("click", function () {
    var explicit = root.getAttribute("data-theme");
    var isDark = explicit
      ? explicit === "dark"
      : window.matchMedia("(prefers-color-scheme: dark)").matches;
    var next = isDark ? "light" : "dark";
    root.setAttribute("data-theme", next);
    store("ea-theme", next);
  });

  /* ------------------------------------------------------- navegación */

  function parseHash() {
    var raw = (location.hash || "").replace(/^#/, "");
    if (!raw) return { chapter: ids[0], anchor: null };
    var chapter = raw.split("--")[0];
    if (ids.indexOf(chapter) === -1) return { chapter: ids[0], anchor: raw };
    return { chapter: chapter, anchor: raw.indexOf("--") > -1 ? raw : null };
  }

  function show(chapterId, anchorId, push) {
    var target = document.getElementById(chapterId);
    if (!target) return;

    Array.prototype.forEach.call(content.querySelectorAll(".chapter"), function (el) {
      el.classList.toggle("is-active", el === target);
    });
    Array.prototype.forEach.call(document.querySelectorAll(".navlink"), function (a) {
      if (a.dataset.target === chapterId) a.setAttribute("aria-current", "true");
      else a.removeAttribute("aria-current");
    });

    title.textContent = labelOf[chapterId] || "";
    document.title = (labelOf[chapterId] ? labelOf[chapterId] + " · " : "") +
      "Electrónica Analógica MTJ-1011";

    if (push && location.hash !== "#" + (anchorId || chapterId)) {
      history.pushState(null, "", "#" + (anchorId || chapterId));
    }

    if (anchorId) {
      var el = document.getElementById(anchorId);
      if (el) { settle(el); return; }
    }
    window.scrollTo(0, 0);
  }

  /* El MathML se maqueta despues del primer scroll y empuja el destino hacia
     abajo, asi que reasentamos hasta que la posicion deje de moverse. */
  function settle(el) {
    var tries = 0;
    function step() {
      var before = el.getBoundingClientRect().top;
      el.scrollIntoView({ block: "start" });
      var after = el.getBoundingClientRect().top;
      tries++;
      if (tries < 8 && Math.abs(after - before) > 1) requestAnimationFrame(step);
    }
    step();
    setTimeout(step, 120);
    setTimeout(step, 400);
  }

  function route(push) {
    var p = parseHash();
    show(p.chapter, p.anchor, push === true);
  }

  window.addEventListener("hashchange", function () { route(false); closeDrawer(); });

  document.addEventListener("click", function (ev) {
    var a = ev.target.closest ? ev.target.closest('a[href^="#"]') : null;
    if (!a) return;
    var raw = a.getAttribute("href").slice(1);
    if (!raw) return;
    var chapter = raw.split("--")[0];
    if (ids.indexOf(chapter) === -1) return;
    ev.preventDefault();
    show(chapter, raw.indexOf("--") > -1 ? raw : null, true);
    closeDrawer();
    hideResults();
  });

  window.addEventListener("popstate", function () { route(false); });

  /* --------------------------------------------------------- cajón móvil */

  function openDrawer() {
    sidebar.classList.add("is-open");
    scrim.hidden = false;
    document.getElementById("menu").setAttribute("aria-expanded", "true");
  }
  function closeDrawer() {
    sidebar.classList.remove("is-open");
    scrim.hidden = true;
    document.getElementById("menu").setAttribute("aria-expanded", "false");
  }
  document.getElementById("menu").addEventListener("click", function () {
    if (sidebar.classList.contains("is-open")) closeDrawer(); else openDrawer();
  });
  scrim.addEventListener("click", closeDrawer);

  /* ------------------------------------------------------------ buscador */

  function fold(s) {
    return s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
  }

  var haystack = index.map(function (e) {
    return { c: e.c, a: e.a, t: e.t, l: e.l, k: fold(e.t), ck: fold(labelOf[e.c] || "") };
  });
  chapters.forEach(function (c) {
    haystack.unshift({ c: c.id, a: c.id, t: c.label, l: 1, k: fold(c.label), ck: fold(c.group) });
  });

  function hideResults() { results.hidden = true; results.innerHTML = ""; }

  function search() {
    var term = fold(q.value.trim());
    if (term.length < 2) { hideResults(); return; }
    var hits = [];
    for (var i = 0; i < haystack.length && hits.length < 40; i++) {
      var h = haystack[i];
      if (h.k.indexOf(term) > -1 || h.ck.indexOf(term) > -1) hits.push(h);
    }
    if (!hits.length) {
      results.innerHTML = '<p class="empty">Sin resultados para «' +
        q.value.replace(/[<>&]/g, "") + '».</p>';
      results.hidden = false;
      return;
    }
    results.innerHTML = hits.map(function (h) {
      return '<a href="#' + h.a + '">' + h.t.replace(/[<>&]/g, "") +
        '<span class="rc">' + (labelOf[h.c] || "") + "</span></a>";
    }).join("");
    results.hidden = false;
  }

  q.addEventListener("input", search);
  q.addEventListener("focus", search);
  document.addEventListener("click", function (ev) {
    if (!(ev.target.closest && ev.target.closest(".searchbox"))) hideResults();
  });
  document.addEventListener("keydown", function (ev) {
    if (ev.key === "Escape") { hideResults(); closeDrawer(); q.blur(); }
    if (ev.key === "/" && document.activeElement !== q) {
      ev.preventDefault(); q.focus(); q.select(); openIfMobile();
    }
  });
  function openIfMobile() {
    if (window.matchMedia("(max-width: 900px)").matches) openDrawer();
  }

  /* ------------------------------------------------------------ impresión */

  var reopen = [];
  window.addEventListener("beforeprint", function () {
    reopen = [];
    Array.prototype.forEach.call(document.querySelectorAll("details"), function (d) {
      if (!d.open) { reopen.push(d); d.open = true; }
    });
    Array.prototype.forEach.call(document.querySelectorAll(".chapter"), function (c) {
      c.classList.add("is-active");
    });
  });
  window.addEventListener("afterprint", function () {
    reopen.forEach(function (d) { d.open = false; });
    reopen = [];
    route(false);
  });

  route(false);
})();
