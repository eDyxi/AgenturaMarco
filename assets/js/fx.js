/* AGENTURA MARCO – fx.js (sdílené pro všechny stránky): smooth scroll, reveal, balónkový kurzor, úvodní scénka s dinem, pin služeb */
(function () {
  var RM = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var FINE = matchMedia("(hover:hover) and (pointer:fine)").matches;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------- úvodní scénka: dino vykoukne zespodu → rozhlédne se → 3× ťukne drápem (první praskliny) → úsměv a mrknutí →
     nápřah a úder (praskliny přes celou obrazovku) → střepy odpadnou → karta T-Rexe s ROAR! → po 1,5 s balónky odhalí stránku.
     Plynulost: pohyblivé části jsou samostatné vrstvy (jen transform/opacity), bod úderu, praskliny i textury střepů se
     předpočítají během úsměvu (po 1 střepu na snímek), v okamžiku úderu a rozpadu se už jen přepínají třídy. ---------- */
  function dino(done) {
    var el = $(".dino-intro");
    if (!el || !document.documentElement.classList.contains("dino")) { if (el) el.remove(); return done(); }
    var stage = $(".di-stage", el), crack = $(".di-crack", el), shards = $(".di-shards", el), box = $(".di-balloons", el), card = $(".di-card", el);
    var H = document.documentElement, M = innerWidth < 700, phase = 0, timers = [], fin = false, CR = [], plan = null;
    try { sessionStorage.setItem("am-dino", "1"); } catch (e) {}
    var COLS = [["#FFD23F", "#FFE98A"], ["#38B6FF", "#9EDCFF"], ["#9B7BE0", "#CDB8F5"], ["#43C463", "#A6EBB6"], ["#FF9F1C", "#FFD08A"]];
    var EV = ["pointerdown", "wheel", "touchmove", "keydown"];
    function at(t, f) { timers.push(setTimeout(f, t)); }
    function cls(c) { el.classList.add(c); }
    function finish() { if (!fin) { fin = true; H.classList.add("dino-free"); done(); } }
    function cleanup(ms) {
      EV.forEach(function (e) { removeEventListener(e, skip); });
      setTimeout(function () { el.remove(); H.classList.remove("dino", "dino-free"); }, ms);
    }
    /* klik kamkoli = přeskočit; po odhalení vede klik na kartu na trex.html */
    function skip(e) {
      if (phase >= 4 && e && ((e.target && e.target.closest && e.target.closest(".di-card")) || e.key === "Tab" || e.key === "Enter")) return;
      timers.forEach(clearTimeout); timers = []; phase = 9;
      cls("skip"); finish(); cleanup(360);
    }
    EV.forEach(function (e) { addEventListener(e, skip, { passive: true }); });
    if (card.querySelector("img").decode) card.querySelector("img").decode().catch(function () {});

    var f1 = function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); };
    function rel(r) { var s = stage.getBoundingClientRect(); return [r[0] - s.left, r[1] - s.top]; }
    function tip() { var s = $(".dn-tip", el).getBoundingClientRect(); return rel([s.left + s.width / 2, s.top + s.height / 2]); }
    /* dávka prasklin = vlastní svg (tmavá + světlá čára), vystřelí od bodu o (transform-origin); malé svg sm je 240×240 kolem bodu */
    function draw(d, o, delay, dur, sm) {
      CR.push([d, sm]);
      var ox = sm ? 120 : o[0], oy = sm ? 120 : o[1], pos = sm ? "left:" + (o[0] - 120).toFixed(1) + "px;top:" + (o[1] - 120).toFixed(1) + "px;" : "";
      if (sm) d = d.replace(/(-?[\d.]+) (-?[\d.]+)/g, function (m, x, y) { return (+x - o[0] + 120).toFixed(1) + " " + (+y - o[1] + 120).toFixed(1); });
      return '<svg class="' + (sm ? "sm" : "") + '" style="' + pos + "transform-origin:" + ox.toFixed(1) + "px " + oy.toFixed(1) + "px;--d:" + delay + "s;--t:" + dur + 's"><path class="k1" d="' + d + '"/><path class="k2" d="' + d + '"/></svg>';
    }
    function dot(c, p) { return '<i class="' + c + '" style="left:' + p[0].toFixed(1) + "px;top:" + p[1].toFixed(1) + 'px"></i>'; }
    var SH = { sh1: [[0, 0], [-4, 3], [4, -3], [-2, 2], [0, 0]], sh2: [[0, 0], [-11, 7], [10, -8], [-7, 6], [6, -4], [-3, 2], [0, 0]] };
    function shakeIt(c) { stage.animate(SH[c].map(function (q) { return { transform: "translate(" + q[0] + "px," + q[1] + "px)" }; }), { duration: c === "sh1" ? 200 : 360, easing: "linear" }); }

    /* ťuknutí: kroužek; 2. a 3. ťuknutí nakřupne sklo (krátké paprsky) + mini shake */
    function tap(k) {
      var p = tip(), h = dot("tick", p);
      if (k < 1) return crack.insertAdjacentHTML("beforeend", h);
      var n = k === 1 ? 5 : 4, d = "", a0 = Math.random() * 6.28;
      for (var i = 0; i < n; i++) {
        var a = a0 + (i / n) * 6.283 + (Math.random() - .5) * .5, b = a + (Math.random() - .5) * .5;
        var r1 = (k === 1 ? 14 : 24) + Math.random() * 12, r2 = r1 + (k === 1 ? 24 : 42) + Math.random() * 30;
        d += "M" + f1(p) + " L" + f1([p[0] + Math.cos(a) * r1, p[1] + Math.sin(a) * r1]) + " L" + f1([p[0] + Math.cos(b) * r2, p[1] + Math.sin(b) * r2]) + " ";
      }
      crack.insertAdjacentHTML("beforeend", h + draw(d, p, 0, .18, true)); shakeIt("sh1");
    }

    /* bod úderu = špička drápu v koncové póze úderu (stejná matice jako @keyframes dnPunch: origin 78,6 % 100 %,
       translate(−1,9 %, −4 %) rotate(−8°) scale(1.42)), spočítaná z boxu ruky → praskliny i střepy jdou připravit předem */
    function punchTip() {
      var r = $(".di-bob", el).getBoundingClientRect(), w = r.width, h = r.height, ox = .786 * w, oy = h, px = 360 / 420 * w - ox, py = 140 / 400 * h - oy;
      var a = -8 * Math.PI / 180, s = 1.42, x = ox - .019 * w + s * (px * Math.cos(a) - py * Math.sin(a)), y = oy - .04 * h + s * (px * Math.sin(a) + py * Math.cos(a));
      return rel([r.left + x, r.top + y]);
    }
    /* plán úderu: paprsky až za okraj (pro střepy), čáry jen k okraji obrazovky (+40 px), 2 prstence, odbočky */
    function prepare() {
      if (phase > 2 || plan) return;
      var p = punchTip(), x = p[0], y = p[1], W = stage.offsetWidth, Hh = stage.offsetHeight, R = Math.hypot(W, Hh) * 1.5, n = M ? 5 : 7, a0 = Math.random() * 6.28, rays = [];
      for (var i = 0; i < n; i++) {
        var a = a0 + (i / n) * 6.283 + (Math.random() - .5) * .3;
        var j = function (r, s) { var b = a + (Math.random() - .5) * s; return [x + Math.cos(b) * r, y + Math.sin(b) * r]; };
        rays.push([j(70 + Math.random() * 50, .2), j((M ? 170 : 230) + Math.random() * 110, .14), j(R, 0)]);
      }
      var d = "", ring = "", br = "";
      rays.forEach(function (q, i) {
        var nx = rays[(i + 1) % n], dx = q[2][0] - q[1][0], dy = q[2][1] - q[1][1], L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L;
        var t = Math.max(0, Math.min(ux > 0 ? (W + 40 - q[1][0]) / ux : ux < 0 ? (-40 - q[1][0]) / ux : 1e9, uy > 0 ? (Hh + 40 - q[1][1]) / uy : uy < 0 ? (-40 - q[1][1]) / uy : 1e9));
        d += "M" + f1(p) + " L" + f1(q[0]) + " L" + f1(q[1]) + " L" + f1([q[1][0] + ux * t, q[1][1] + uy * t]) + " ";
        ring += "M" + f1(q[0]) + " L" + f1(nx[0]) + " M" + f1(q[1]) + " L" + f1(nx[1]) + " ";
        var s = 120 + Math.random() * 160, sx = q[1][0] + ux * s, sy = q[1][1] + uy * s, ba = (i % 2 ? .6 : -.6), bl = 50 + Math.random() * 70;
        br += "M" + f1([sx, sy]) + " L" + f1([sx + (ux * Math.cos(ba) - uy * Math.sin(ba)) * bl, sy + (ux * Math.sin(ba) + uy * Math.cos(ba)) * bl]) + " ";
      });
      plan = { p: p, rays: rays, W: W, Hh: Hh, html: draw(d, p, 0, .3) + draw(ring, p, .06, .22) + draw(br, p, .12, .22) + dot("flash", p), todo: [] };
      var src = cracksOn(base && base[3] === W && base[4] === Hh ? base : glass(W, Hh));
      rays.forEach(function (q, i) { var nx = rays[(i + 1) % n]; [[[x, y], q[1], nx[1]], [q[1], q[2], nx[2], nx[1]]].forEach(function (pg) { plan.todo.push(function () { shard(pg, src); }); }); });
      (function step() { if (phase > 3 || !plan.todo.length) return; plan.todo.shift()(); requestAnimationFrame(step); })();
    }
    /* sklo (tma, odlesky, vinětace, parapet) do canvasu stejnými gradienty jako CSS – kreslí se hned na začátku, kdy je scéna
       statická (první 2D canvas = kompilace shaderů); praskliny se domalují v prepare() */
    var base = null;
    function glass(W, Hh) {
      var dpr = Math.min(2, devicePixelRatio || 1), cv = document.createElement("canvas"), g = cv.getContext("2d"), gr;
      cv.width = Math.round(W * dpr); cv.height = Math.round(Hh * dpr); g.scale(dpr, dpr);
      gr = g.createLinearGradient(0, 0, 0, Hh); gr.addColorStop(0, "rgba(13,15,36,.9)"); gr.addColorStop(1, "rgba(24,19,56,.94)"); g.fillStyle = gr; g.fillRect(0, 0, W, Hh);
      function ell(cx, cy, rx, ry, stops) { g.save(); g.translate(cx, cy); g.scale(rx, ry); var r = g.createRadialGradient(0, 0, 0, 0, 0, 1); stops.forEach(function (st) { r.addColorStop(st[0], st[1]); }); g.fillStyle = r; g.fillRect(-cx / rx, -cy / ry, W / rx, Hh / ry); g.restore(); }
      ell(W / 2, Hh, W * .58, Hh * .52, [[0, "rgba(122,86,196,.5)"], [.72, "rgba(122,86,196,0)"]]);
      var a = 112 * Math.PI / 180, ux = Math.sin(a), uy = -Math.cos(a), L = Math.abs(W * ux) + Math.abs(Hh * uy);
      gr = g.createLinearGradient(W / 2 - ux * L / 2, Hh / 2 - uy * L / 2, W / 2 + ux * L / 2, Hh / 2 + uy * L / 2);
      [[.16, 0], [.21, .07], [.29, .02], [.33, 0], [.57, 0], [.60, .05], [.66, 0]].forEach(function (st) { gr.addColorStop(st[0], "rgba(255,255,255," + st[1] + ")"); });
      g.fillStyle = gr; g.fillRect(0, 0, W, Hh);
      ell(W / 2, Hh / 2, W * .75, Hh * .7, [[.55, "rgba(0,0,0,0)"], [1, "rgba(0,0,0,.45)"]]);
      gr = g.createLinearGradient(0, Hh, 0, Hh * .87); gr.addColorStop(0, "rgba(8,9,24,.85)"); gr.addColorStop(1, "rgba(8,9,24,0)"); g.fillStyle = gr; g.fillRect(0, Hh * .87, W, Hh * .13);
      return [cv, dpr, g, W, Hh];
    }
    function cracksOn(b) {
      var g = b[2]; g.lineCap = g.lineJoin = "round";
      CR.forEach(function (c) { var p = new Path2D(c[0]);
        g.strokeStyle = "rgba(10,12,30,.85)"; g.lineWidth = c[1] ? 2 : 2.6; g.stroke(p);
        g.save(); g.translate(1.5, 1.5); g.strokeStyle = "rgba(255,255,255,.92)"; g.lineWidth = c[1] ? 1.1 : 1.3; g.stroke(p); g.restore(); });
      return b;
    }
    /* střep = malý canvas o velikosti bboxu polygonu (výřez přes clip), stojí neviditelně (opacity .001 → už rastrovaný) */
    function shard(pg, src) {
      var W = plan.W, Hh = plan.Hh, x = plan.p[0], y = plan.p[1], dpr = src[1], bx = 1e9, by = 1e9, ex = -1e9, ey = -1e9;
      pg.forEach(function (p) { bx = Math.min(bx, p[0]); by = Math.min(by, p[1]); ex = Math.max(ex, p[0]); ey = Math.max(ey, p[1]); });
      bx = Math.max(0, Math.floor(bx)); by = Math.max(0, Math.floor(by)); ex = Math.min(W, Math.ceil(ex)); ey = Math.min(Hh, Math.ceil(ey));
      if (ex - bx < 2 || ey - by < 2) return;
      var cx = (bx + ex) / 2, cy = (by + ey) / 2, dist = Math.hypot(cx - x, cy - y), dx = (cx - x) / (dist || 1), dy = (cy - y) / (dist || 1);
      var cv = document.createElement("canvas"), g = cv.getContext("2d"), w = ex - bx, h = ey - by;
      cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr); cv.className = "di-shard";
      g.scale(dpr, dpr); g.beginPath(); pg.forEach(function (p, k) { g[k ? "lineTo" : "moveTo"](p[0] - bx, p[1] - by); }); g.closePath(); g.clip();
      g.drawImage(src[0], bx * dpr, by * dpr, w * dpr, h * dpr, 0, 0, w, h);
      g.strokeStyle = "rgba(255,255,255,.35)"; g.lineWidth = 1.2; g.stroke();          /* světlá hrana střepu */
      cv.style.cssText = "left:" + bx + "px;top:" + by + "px;width:" + w + "px;height:" + h + "px;--px:" + (dx * 8).toFixed(1) + "px;--py:" + (dy * 8).toFixed(1) +
        "px;--tx:" + (dx * 70 + (Math.random() - .5) * 90).toFixed(0) + "px;--ty:" + (Hh * (.95 + Math.random() * .4)).toFixed(0) + "px;--r:" + ((Math.random() - .5) * 140).toFixed(0) +
        "deg;--d:" + (Math.min(.26, dist / 3200) + Math.random() * .08).toFixed(2) + "s;--t:" + (.9 + Math.random() * .3).toFixed(2) + "s";
      shards.appendChild(cv);
    }
    /* úder: připravené praskliny + záblesk, velký shake */
    function impact() {
      if (phase > 2) return; prepare(); phase = 3;
      crack.insertAdjacentHTML("beforeend", plan.html); shakeIt("sh2");
    }
    function shatter() {
      if (phase !== 3) return;
      while (plan.todo.length) plan.todo.shift()();
      phase = 4; cls("shatter");
      at(80, function () { cls("reveal"); card.tabIndex = 0; });
      at(1500, function () { shards.innerHTML = ""; });
      /* karta ~2,6 s → balónky odhalí stránku; dokud je nad kartou myš (nebo fokus), čeká – zákazník má čas kliknout */
      var leave = function () { if (phase === 4) at(700, out); };
      function out() {
        if (phase !== 4) return;
        if (card.matches(":hover") || card.matches(":focus-visible")) { cls("hold"); return; }
        phase = 5; card.removeEventListener("pointerleave", leave); card.removeEventListener("blur", leave);
        cls("out"); at(1500, finish); cleanup(2300);
      }
      card.addEventListener("pointerleave", leave); card.addEventListener("blur", leave);
      at(2600, out);
    }
    function balloons() {
      var m = M ? 9 : 14, bl = "";
      for (var i = 0; i < m; i++) {
        var c = COLS[i % COLS.length], w = (M ? 56 : 80) + Math.random() * (M ? 40 : 70);
        bl += '<i class="di-bl" style="--x:' + ((i / m) * 104 - 4 + Math.random() * 5).toFixed(1) + "%;--w:" + w.toFixed(0) + "px;--c:" + c[0] + ";--c2:" + c[1] +
          ";--d:" + (Math.random() * .35).toFixed(2) + "s;--t:" + (1.5 + Math.random() * .5).toFixed(2) + "s;--r:" + (Math.random() * 16 - 8).toFixed(1) + 'deg"></i>';
      }
      box.innerHTML = bl;
    }
    function run() {
      cls("go"); phase = 1;
      at(720, function () { cls("look"); });
      at(1000, function () { cls("arm"); });
      at(1450, function () { cls("taps"); phase = 2; });
      [90, 290, 490].forEach(function (o, k) { at(1450 + o, function () { tap(k); }); });
      at(2100, function () { cls("smile"); });
      at(2160, prepare);
      at(2520, function () { cls("wind"); });
      at(2740, function () { cls("punch"); });
      at(2880, impact);
      at(3140, shatter);
    }
    /* načítání stránky dělá první vteřinu dlouhé snímky → překryv je vidět hned, pohyb začne, až 8 snímků po sobě stihne < 25 ms (max 1,8 s) */
    var ok = 0, last = 0, t0 = performance.now(), ran = false;
    requestAnimationFrame(function () { base = glass(stage.offsetWidth, stage.offsetHeight); balloons(); });
    (function wait(t) {
      if (ran || phase === 9) return;
      ok = last && t - last < 25 ? ok + 1 : 0; last = t;
      if (ok >= 8 || t - t0 > 1800) { ran = true; run(); } else requestAnimationFrame(wait);
    })(0);
  }

  /* ---------- smooth scroll (Lenis) ---------- */
  var lenis = null;
  function smooth() {
    if (RM || !window.Lenis || !FINE) return;
    lenis = new Lenis({
      lerp: 0.085, wheelMultiplier: 1, smoothWheel: true, syncTouch: false,
      /* modaly (poptávka, košík) a vnořené scrollovací boxy scrollují nativně */
      prevent: function (n) { return !!(n && n.closest && n.closest(".pq-card,.kk-list,[data-lenis-prevent]")); }
    });
    window.lenis = lenis;
    (function raf(t) { lenis.raf(t); requestAnimationFrame(raf); })(performance.now());
    /* když modal zamkne body (overflow:hidden), zastav i Lenis */
    new MutationObserver(function () {
      if (document.body.style.overflow === "hidden") lenis.stop(); else lenis.start();
    }).observe(document.body, { attributes: true, attributeFilter: ["style"] });
    document.addEventListener("click", function (e) {
      var a = e.target.closest('a[href^="#"]'); if (!a) return;
      var id = a.getAttribute("href").slice(1), t = id && document.getElementById(id);
      if (t) { e.preventDefault(); lenis.scrollTo(t, { offset: -20, duration: 1.1 }); }
    });
  }

  /* ---------- reveal sekcí ---------- */
  function reveal() {
    if (RM || !("IntersectionObserver" in window)) return;
    var els = $$("main > section:not(.hero):not(.page-hero) > .wrap > .center, .fleet-head, .page-cta .wrap > *, .extra");
    var vh = innerHeight;
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }); }, { rootMargin: "0px 0px -8% 0px" });
    els.forEach(function (el) {
      if (el.getBoundingClientRect().top < vh * 0.92) return; /* co je vidět hned, se neschovává */
      var sib = el.parentElement ? Array.prototype.indexOf.call(el.parentElement.children, el) : 0;
      el.style.setProperty("--d", Math.min(sib % 4, 3) * 0.07 + "s");
      el.classList.add("rv"); io.observe(el);
    });
  }

  /* ---------- sdílené styly: kurzor, lightbox, měkký levý okraj karuselů ---------- */
  function css() {
    var s = document.createElement("style");
    s.textContent =
      "html.am-nocur,html.am-nocur *{cursor:none!important}html.am-nocur input:not([type=checkbox]):not([type=radio]):not([type=range]),html.am-nocur textarea,html.am-nocur select,html.am-nocur iframe{cursor:auto!important}" +
      ".am-cur{position:fixed;left:0;top:0;z-index:2147483600;pointer-events:none;opacity:0;transition:opacity .2s;will-change:transform}" +
      ".am-bal{position:absolute;left:-12px;top:-14px;width:24px;height:29px;border-radius:50% 50% 47% 47%/56% 56% 44% 44%;transform-origin:50% 50%;" +
        "background:radial-gradient(ellipse 24% 30% at 30% 25%,#fff 0,rgba(255,255,255,.9) 35%,rgba(255,255,255,0) 72%),radial-gradient(ellipse 18% 12% at 66% 74%,rgba(255,255,255,.75),rgba(255,255,255,0) 80%),radial-gradient(circle at 40% 34%,#FF8CC6 0,#FF2E93 42%,#C80F6B 78%,#7E0844 100%);" +
        "box-shadow:0 0 0 1.6px #141414,inset -5px -7px 9px rgba(70,0,35,.35),inset 3px 2px 5px rgba(255,255,255,.85),0 6px 11px rgba(0,0,0,.3);transition:opacity .15s,scale .45s cubic-bezier(.3,1.7,.5,1)}.am-rib{position:absolute;left:0;top:0;width:24px;height:29px;overflow:visible;pointer-events:none}" +
      ".am-bal::before{content:'';position:absolute;left:5px;top:5px;width:7px;height:11px;border-radius:50%;border-left:2px solid rgba(255,255,255,.95);rotate:16deg}" +
      ".am-bal::after{content:'';position:absolute;left:50%;bottom:-4px;width:7px;height:5px;translate:-50% 0;background:#141414;clip-path:polygon(50% 0,100% 100%,0 100%)}" +
      ".am-dot{position:absolute;left:-3px;top:-3px;width:6px;height:6px;border-radius:50%;background:#141414;box-shadow:0 0 0 1.5px #fff;opacity:0;transition:opacity .15s}" +
      ".am-cur.pop .am-bal{opacity:0;scale:1.8;transition:opacity .09s,scale .09s}.am-cur.pop .am-dot{opacity:1}" +
      ".am-cur.inf .am-bal{scale:.15;transition:none}" +
      ".am-str{position:fixed;inset:0;width:100%;height:100%;z-index:2147483599;pointer-events:none}" +
      ".am-pill.am-pill{border:0;border-radius:999px;color:#fff;-webkit-text-stroke:0;box-shadow:0 0 0 2px #fff,0 6px 16px rgba(14,9,36,.4);text-shadow:0 1px 2px rgba(0,0,0,.35);animation:amPill 2.6s ease-in-out infinite}" +
      ".am-pill.c-start{background:linear-gradient(140deg,#FFB547,#E2760F 60%,#B44708)}.am-pill.c-plus{background:linear-gradient(140deg,#C9B8F5,#7E5FC7 55%,#4E3291)}" +
      ".am-pill.c-max{background:linear-gradient(140deg,#FFF0A8,#F2C23A 45%,#B98208);color:#3A2600;text-shadow:0 1px 0 rgba(255,255,255,.45)}.am-pill.c-blue{background:linear-gradient(140deg,#A6DEFF,#38B6FF 50%,#1F7FC9)}" +
      ".tx-sticker.tx-best.am-pill{border:3px solid #fff;box-shadow:0 6px 16px rgba(14,9,36,.4)}" +
      "@keyframes amPill{0%,100%{scale:1}50%{scale:1.06}}@media(prefers-reduced-motion:reduce){.am-pill.am-pill{animation:none}}" +
      ".gal-track.am-sl,.mcar.am-sl{-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 7%,#000 93%,transparent 100%)!important;mask-image:linear-gradient(90deg,transparent 0,#000 7%,#000 93%,transparent 100%)!important}" +
      ".am-lb{position:fixed;inset:0;z-index:2147483500;display:grid;place-items:center;background:rgba(10,12,30,.88);opacity:0;transition:opacity .25s ease;visibility:hidden}" +
      ".am-lb.on{opacity:1;visibility:visible}" +
      ".am-lb img{max-width:min(92vw,1400px);max-height:84vh;border-radius:18px;box-shadow:0 30px 80px rgba(0,0,0,.55);transform-origin:0 0;will-change:transform}" +
      ".am-lb button{position:absolute;border:0;cursor:pointer;color:#1E2A44;background:#FFD23F;border-radius:50%;box-shadow:0 0 0 3px #fff,0 8px 20px rgba(0,0,0,.35);font:900 1.5rem/1 'Baloo 2',sans-serif;display:grid;place-items:center;transition:transform .18s}" +
      ".am-lb button:hover{transform:scale(1.08)}.am-lb button:focus-visible{outline:3px solid #38B6FF;outline-offset:4px}" +
      ".am-lb .x{top:18px;right:18px;width:50px;height:50px;font-size:1.9rem}" +
      ".am-lb .p,.am-lb .n{top:50%;width:48px;height:48px;margin-top:-24px}.am-lb .p{left:18px}.am-lb .n{right:18px}" +
      ".am-lb .c{position:absolute;bottom:18px;left:50%;transform:translateX(-50%);color:#fff;font:800 .95rem/1 'Baloo 2',sans-serif;opacity:.8}" +
      "@media(max-width:700px){.am-lb .p,.am-lb .n{top:auto;bottom:12px;margin:0}.am-lb .x{top:12px;right:12px}}" +
      "@media(prefers-reduced-motion:reduce){.am-lb,.am-lb button,.am-cur i{transition:none}}";
    document.head.appendChild(s);
    /* karusel: jakmile se odjede od začátku, i levý okraj se rozplyne (stejně jako pravý) */
    document.addEventListener("scroll", function (e) {
      var g = e.target; if (!g || !g.classList || !(g.classList.contains("gal-track") || g.classList.contains("mcar"))) return;
      g.classList.toggle("am-sl", g.scrollLeft > 4);
    }, { capture: true, passive: true });
  }

  /* ---------- pilulky (styl z balíčků): barva podle balíčku / významu, bílý lem, mírné dýchání ---------- */
  function pills() {
    var SEL = ".flag,.badge,.btag,.pbadge,.di-badge,.pm-badge,.ftag,.fktag,.baleni-badge,.hp-badge,.tx-best";
    /* barva podle rámečku karty (--acc / --neon): zlatá → max, fialová → plus, modrá → blue, oranžová → start */
    function fromAcc(el) {
      var c = el.closest(".fcard,.mcard,.djc,.fkpack,[data-pm]"); if (!c) return "";
      var v = (getComputedStyle(c).getPropertyValue("--acc") || "").trim(), r, g, b2, m;
      if (/^#([0-9a-f]{6})$/i.test(v)) { m = parseInt(v.slice(1), 16); r = m >> 16; g = (m >> 8) & 255; b2 = m & 255; }
      else { m = (v || getComputedStyle(c).getPropertyValue("--neon") || "").match(/(\d+)\D+(\d+)\D+(\d+)/); if (!m) return ""; r = +m[1]; g = +m[2]; b2 = +m[3]; }
      if (b2 > r && b2 > g) return r > g ? "plus" : "blue";
      if (r > 220 && g < 190) return "start";
      return r >= b2 ? "max" : "plus";
    }
    function kind(el) {
      var t = (el.textContent || "").toUpperCase();
      var k = el.closest(".t-start") ? "start" : el.closest(".t-plus") ? "plus" : el.closest(".t-max") ? "max" : "";
      if (!k && /START|V BALÍČKU|ZDARMA/.test(t)) k = "start";
      if (!k && /\bPLUS\b|SVATB/.test(t)) k = "plus";
      if (!k && /NOVINKA/.test(t)) k = "blue";
      return k || fromAcc(el) || "max";
    }
    function paint(el, k) { el.classList.remove("c-start", "c-plus", "c-max", "c-blue"); el.classList.add("am-pill", "c-" + (k || kind(el))); }
    $$(SEL).forEach(function (el) { paint(el); });
    /* otevřená karta: stejná barva jako pilulka na kartě, ze které se otevřela */
    var src = null;
    document.addEventListener("click", function (e) { var c = e.target.closest && e.target.closest("[data-pm]"); if (c) src = c; }, true);
    function pmPaint(b) { var p = src && src.querySelector(".am-pill"), k = p && (p.className.match(/c-(start|plus|max|blue)/) || [])[1]; paint(b, k || (src ? fromAcc(src.querySelector("*") || src) : "") || ""); }
    function watch(b) { pmPaint(b); new MutationObserver(function () { pmPaint(b); }).observe(b, { childList: true, characterData: true, subtree: true }); }
    var pm = $(".pm-badge");
    if (pm) watch(pm);
    else new MutationObserver(function (ms, ob) { var b = $(".pm-badge"); if (b) { ob.disconnect(); watch(b); } }).observe(document.body, { childList: true });
  }

  /* ---------- kurzor = 3D balónek se stužkou. Balónek sedí přesně na myši (pozice se zapisuje hned v pointermove), náklon podle
     rychlosti, stužka = řetízek bodů (verlet: setrvačnost + gravitace), kreslí se do canvasu jen když se hýbe.
     Klik = balónek praskne (úlomky), stužka spadne, po 0,65 s se balónek znovu nafoukne. ---------- */
  function trail() {
    if (RM || !FINE) return;
    var c = document.createElement("div"); c.className = "am-cur"; c.setAttribute("aria-hidden", "true");
    c.innerHTML = '<i class="am-bal"><svg class="am-rib" viewBox="0 0 24 29"><path fill="none" stroke="rgba(255,255,255,.9)" stroke-width="3.6" stroke-linecap="round"/><path fill="none" stroke="#141414" stroke-width="1.8" stroke-linecap="round"/></svg></i><i class="am-dot"></i>'; document.body.appendChild(c);
    var bal = c.firstChild, ribs = bal.querySelectorAll("path"), sc = 1, hot = false, cv = document.createElement("canvas"); cv.className = "am-str"; cv.setAttribute("aria-hidden", "true"); document.body.appendChild(cv);
    var g = cv.getContext("2d"), dpr = 1, on = false, raf = 0, mx = -99, my = -99, px = -99, vx = 0, ang = 0, popped = false, alpha = 1, tmr = 0;
    var L = 22, tx = 0, ty = 0, tvx = 0, tvy = 0, F = [], box = null, HOT = "a,button,[data-pm],[role=button],label,summary,.tile,.best,.di-card";
    var COL = ["#FF2E93", "#FF8CC6", "#C80F6B", "#1a1a1a"];
    function size() { dpr = Math.min(devicePixelRatio || 1, 2); cv.width = Math.round(innerWidth * dpr); cv.height = Math.round(innerHeight * dpr); g.setTransform(dpr, 0, 0, dpr, 0, 0); box = null; }
    size(); addEventListener("resize", size);
    /* uzlík = spodek balónku po otočení kolem jeho středu (střed je přesně na hrotu myši) */
    function knot() { var r = ang * Math.PI / 180, d = 18.5 * sc; return [mx - Math.sin(r) * d, my + .5 + Math.cos(r) * d]; }
    function hang() { var k = knot(); tx = k[0]; ty = k[1] + L; tvx = tvy = 0; }
    function show(v) { if (on === v) return; on = v; c.style.opacity = v ? "1" : "0"; cv.style.opacity = v ? "1" : "0"; document.documentElement.classList.toggle("am-nocur", v); }
    function kick() { if (!raf) raf = requestAnimationFrame(step); }
    addEventListener("pointermove", function (e) {
      if (e.pointerType && e.pointerType !== "mouse") { show(false); return; }
      mx = e.clientX; my = e.clientY; c.style.transform = "translate3d(" + mx + "px," + my + "px,0)";
      if (!on) { px = mx; ang = 0; hang(); show(true); }
      hot = !!(e.target.closest && e.target.closest(HOT)); kick();
    }, { passive: true });
    document.addEventListener("mouseout", function (e) { if (!e.relatedTarget) show(false); });
    addEventListener("blur", function () { show(false); });
    addEventListener("pointerdown", function (e) {
      if (e.pointerType && e.pointerType !== "mouse") return;
      popped = true; c.classList.remove("inf"); c.classList.add("pop");
      for (var i = 0; i < 9; i++) { var a = i / 9 * 6.283 + Math.random() * .5, s = 2.4 + Math.random() * 2.2;
        F.push({ x: mx, y: my, vx: Math.cos(a) * s, vy: Math.sin(a) * s - 1, r: Math.random() * 6, vr: (Math.random() - .5) * .5, t: 0, c: COL[i % COL.length] }); }
      F.push({ ring: 1, x: mx, y: my, t: 0 });
      clearTimeout(tmr); tmr = setTimeout(function () {
        popped = false; alpha = 1; hang(); c.classList.remove("pop"); c.classList.add("inf");
        requestAnimationFrame(function () { requestAnimationFrame(function () { c.classList.remove("inf"); }); }); kick();
      }, 650);
      kick();
    }, { passive: true });
    function step() {
      raf = 0; var moving = false;
      vx = vx * .75 + (mx - px) * .25; px = mx;
      var ta = Math.max(-18, Math.min(18, -vx * 1.6)); ang += (ta - ang) * .2;
      if (Math.abs(ta - ang) > .05 || Math.abs(vx) > .05) moving = true;
      var ts = hot ? 1.12 : 1; sc += (ts - sc) * .25; if (Math.abs(ts - sc) > .002) moving = true;
      bal.style.transform = "rotate(" + ang.toFixed(2) + "deg) scale(" + sc.toFixed(3) + ")";
      var k = knot();
      /* konec stužky: pružina k bodu pod uzlíkem, silné tlumení (žádné švihání do stran) */
      if (popped) { alpha = Math.max(0, alpha - .05); tvy += .6; tx += tvx; ty += tvy; moving = true; }
      else {
        tvx = (tvx + (k[0] - tx) * .16) * .62; tvy = (tvy + (k[1] + L - ty) * .16) * .62; tx += tvx; ty += tvy;
        var dx = tx - k[0], dy = ty - k[1], d = Math.hypot(dx, dy); if (d > L) { tx = k[0] + dx / d * L; ty = k[1] + dy / d * L; }
        if (Math.abs(tvx) + Math.abs(tvy) > .03) moving = true;
      }
      if (box) g.clearRect(box[0], box[1], box[2] - box[0], box[3] - box[1]);
      var x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      function grow(x, y, m) { x0 = Math.min(x0, x - m); y0 = Math.min(y0, y - m); x1 = Math.max(x1, x + m); y1 = Math.max(y1, y + m); }
      if (!popped) {
        var r = -ang * Math.PI / 180, wx = tx - mx, wy = ty - (my + .5), lx = (wx * Math.cos(r) - wy * Math.sin(r)) / sc + 12, ly = (wx * Math.sin(r) + wy * Math.cos(r)) / sc + 14.5;
        var d2 = "M12 33Q" + (12 + (lx - 12) * .2).toFixed(1) + " " + (33 + (ly - 33) * .55).toFixed(1) + " " + lx.toFixed(1) + " " + ly.toFixed(1);
        ribs[0].setAttribute("d", d2); ribs[1].setAttribute("d", d2);
      }
      F = F.filter(function (f) { return (f.t += 1 / 28) < 1; });
      F.forEach(function (f) {
        g.globalAlpha = 1 - f.t;
        if (f.ring) { var rr = 6 + f.t * 26; g.strokeStyle = "#141414"; g.lineWidth = 2.5 * (1 - f.t) + .5; g.beginPath(); g.arc(f.x, f.y, rr, 0, 6.283); g.stroke(); grow(f.x, f.y, rr + 4); return; }
        f.vy += .22; f.x += f.vx; f.y += f.vy; f.r += f.vr;
        g.save(); g.translate(f.x, f.y); g.rotate(f.r); g.fillStyle = f.c; g.strokeStyle = "#141414"; g.lineWidth = 1; g.beginPath(); g.moveTo(-4, -2); g.quadraticCurveTo(0, -5, 4, -2); g.lineTo(2, 3); g.lineTo(-3, 2); g.closePath(); g.fill(); g.stroke(); g.restore();
        grow(f.x, f.y, 8);
      });
      g.globalAlpha = 1; box = x0 < 1e9 ? [x0, y0, x1, y1] : null;
      if (moving || F.length) raf = requestAnimationFrame(step);
    }
    document.addEventListener("visibilitychange", function () { if (document.hidden && raf) { cancelAnimationFrame(raf); raf = 0; } });
  }

  /* ---------- velká karta (.fkpack): otáčí se za kurzorem kdekoli na obrazovce (±4°), mimo obrazovku se vypne ---------- */
  function tilt() {
    if (RM || !FINE) return;
    var cards = $$(".fkpack"); if (!cards.length) return;
    var vis = [], mx = innerWidth / 2, my = innerHeight / 2, raf = 0;
    var st = cards.map(function (el) { return { el: el, cx: 0, cy: 0 }; });
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { var s = st[cards.indexOf(e.target)]; s.on = e.isIntersecting; if (!s.on) { s.cx = s.cy = 0; e.target.style.setProperty("--rx", "0deg"); e.target.style.setProperty("--ry", "0deg"); e.target.classList.remove("tilting"); } }); kick(); });
    cards.forEach(function (el) { io.observe(el); });
    function kick() { if (!raf) raf = requestAnimationFrame(step); }
    function step() {
      raf = 0; var more = false;
      st.forEach(function (s) { if (!s.on || !s.el.classList.contains("in")) return;
        var r = s.el.getBoundingClientRect(), tx = Math.max(-1, Math.min(1, (mx - (r.left + r.width / 2)) / (innerWidth / 2))) * 4,
            ty = -Math.max(-1, Math.min(1, (my - (r.top + r.height / 2)) / (innerHeight / 2))) * 3;
        s.cx += (tx - s.cx) * .08; s.cy += (ty - s.cy) * .08; s.el.classList.add("tilting");
        s.el.style.setProperty("--ry", s.cx.toFixed(2) + "deg"); s.el.style.setProperty("--rx", s.cy.toFixed(2) + "deg");
        if (Math.abs(tx - s.cx) > .02 || Math.abs(ty - s.cy) > .02) more = true; });
      if (more) kick();
    }
    addEventListener("pointermove", function (e) { if (e.pointerType !== "mouse") return; mx = e.clientX; my = e.clientY; kick(); }, { passive: true });
    addEventListener("scroll", kick, { passive: true });
  }

  /* ---------- lightbox: odkaz na fotku se otevře v překryvu s křížkem (Esc / klik vedle zavře), fotka se zvětší z náhledu a zmenší zpět ---------- */
  function lightbox() {
    var SEL = 'a[href$=".webp"],a[href$=".jpg"],a[href$=".jpeg"],a[href$=".png"]';
    var box = null, img, cnt, list = [], i = 0, src = null, last = null;
    function build() {
      box = document.createElement("div"); box.className = "am-lb"; box.setAttribute("role", "dialog"); box.setAttribute("aria-modal", "true"); box.setAttribute("aria-label", "Fotka");
      box.setAttribute("data-lenis-prevent", "");
      box.innerHTML = '<img alt=""><button class="x" type="button" aria-label="Zavřít">×</button><button class="p" type="button" aria-label="Předchozí fotka">‹</button><button class="n" type="button" aria-label="Další fotka">›</button><span class="c"></span>';
      document.body.appendChild(box); img = box.querySelector("img"); cnt = box.querySelector(".c");
      box.addEventListener("click", function (e) {
        if (e.target.closest(".p")) return go(-1); if (e.target.closest(".n")) return go(1);
        if (e.target !== img) close();
      });
      addEventListener("keydown", function (e) {
        if (!box.classList.contains("on")) return;
        if (e.key === "Escape") close(); else if (e.key === "ArrowLeft") go(-1); else if (e.key === "ArrowRight") go(1);
      });
    }
    function thumb(a) { var t = a.querySelector("img"); return t || a; }
    function fly(from, back, done) {          /* FLIP mezi náhledem a fotkou v překryvu */
      var r1 = img.getBoundingClientRect(), r0 = from && from.getBoundingClientRect();
      if (RM || !r0 || !r0.width || !r1.width || r0.bottom < 0 || r0.top > innerHeight) { if (done) done(); return; }
      var tf = "translate(" + (r0.left - r1.left) + "px," + (r0.top - r1.top) + "px) scale(" + (r0.width / r1.width) + "," + (r0.height / r1.height) + ")";
      img.style.transition = "none"; img.style.transform = back ? "none" : tf; img.getBoundingClientRect();
      img.style.transition = "transform .32s cubic-bezier(.2,.8,.2,1)"; img.style.transform = back ? tf : "none";
      if (done) setTimeout(done, 320);
    }
    function show(k, anim) {
      i = (k + list.length) % list.length; src = list[i];
      var t = thumb(src); img.src = (t.currentSrc || t.src || src.href);
      var full = new Image(); full.onload = function () { if (list[i] === src) img.src = src.href; }; full.src = src.href;
      cnt.textContent = list.length > 1 ? (i + 1) + " / " + list.length : "";
      box.querySelector(".p").hidden = box.querySelector(".n").hidden = list.length < 2;
      if (anim) { var go2 = function () { fly(t, false); }; if (img.complete) go2(); else img.onload = function () { img.onload = null; go2(); }; }
    }
    function open(a) {
      if (!box) build();
      var scope = a.closest(".gal-track,.mcar,.fleet-track,.fgrid,.fleet,section") || a.parentNode;
      list = [].slice.call(scope.querySelectorAll(SEL)); if (list.indexOf(a) < 0) list = [a];
      last = document.activeElement; document.body.style.overflow = "hidden";
      box.classList.add("on"); show(list.indexOf(a), true); box.querySelector(".x").focus({ preventScroll: true });
    }
    function go(d) { if (list.length > 1) { img.style.transition = "none"; img.style.transform = "none"; show(i + d, false); } }
    function close() {
      fly(thumb(src), true, function () { box.classList.remove("on"); img.style.transform = "none"; });
      document.body.style.overflow = ""; if (last && last.focus) last.focus({ preventScroll: true });
    }
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest(SEL);
      if (!a || e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey) return;
      e.preventDefault(); open(a);
    });
  }

  /* ---------- služby: pinovaná scéna (index) ---------- */
  function services() {
    var sec = $(".svc"); if (!sec) return;
    var tiles = $$(".tiles-row .tile", sec), panels = $$(".svc-panel", sec), dots = $$(".svc-dots i", sec), cur = -1;
    var mq = matchMedia("(min-width:1024px) and (min-height:760px)");
    function set(i) {
      if (i === cur) return; cur = i;
      tiles.forEach(function (t, k) { t.classList.toggle("on", k === i); });
      panels.forEach(function (p, k) { p.classList.toggle("on", k === i); p.setAttribute("aria-hidden", k === i ? "false" : "true"); p.tabIndex = k === i ? 0 : -1; });
      dots.forEach(function (d, k) { d.classList.toggle("on", k === i); });
    }
    function upd() {
      if (!mq.matches) return;
      var r = sec.getBoundingClientRect(), span = sec.offsetHeight - innerHeight;
      var p = Math.min(1, Math.max(0, -r.top / (span || 1)));
      set(Math.min(panels.length - 1, Math.floor(p * panels.length)));
    }
    tiles.forEach(function (t, k) {
      t.addEventListener("mouseenter", function () { if (mq.matches) set(k); });
      t.addEventListener("focus", function () { if (mq.matches) set(k); });
    });
    set(0); upd();
    addEventListener("scroll", upd, { passive: true }); addEventListener("resize", upd);
  }

  /* index: data-fx="scroll" = jen plynulý scroll, zbytek stránky beze změny */
  /* ---------- hlava T-Rexe: natáčí se při scrollu (karta na indexu), hover = kouknutí ---------- */
  function heads() {
    var H = [].slice.call(document.querySelectorAll("[data-headscroll]")); if (!H.length || RM) return;
    var hov = H.map(function () { return 0; }), raf = 0;
    function set() { raf = 0; var vh = innerHeight;
      H.forEach(function (h, i) { var r = h.getBoundingClientRect(), p = (r.top + r.height / 2 - vh / 2) / vh;
        h.style.transform = "rotate(" + (Math.max(-9, Math.min(4, p * 16)) + hov[i]).toFixed(2) + "deg)"; }); }
    function q() { if (!raf) raf = requestAnimationFrame(set); }
    H.forEach(function (h, i) { var card = h.closest("a,article,.best") || h;
      card.addEventListener("pointerenter", function (e) { if (e.pointerType === "mouse") { hov[i] = -7; q(); } });
      card.addEventListener("pointerleave", function () { hov[i] = 0; q(); }); });
    addEventListener("scroll", q, { passive: true }); addEventListener("resize", q); q();
  }
  function start() { smooth(); heads(); if (document.body.getAttribute("data-fx") === "scroll") return; reveal(); services(); }
  function boot() { css(); trail(); lightbox(); tilt(); pills(); dino(start); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
