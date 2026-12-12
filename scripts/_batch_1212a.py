# Dávka 2026-12-12 a: nové pilulky místo všech starých štítků (karty, velké karty, video, T-Rex, otevřené karty),
# zvýraznění u stolních her jako nálepka, kurzor = černobílý balónek se stabilní stužkou (pružina, nemůže ulétnout)
import io, os, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(p): return io.open(os.path.join(R, p), encoding='utf8', newline='').read()
def wr(p, s): io.open(os.path.join(R, p), 'w', encoding='utf8', newline='').write(s)
def sub(s, old, new, p=''):
    n = s.count(old); assert n == 1, (p, n, old[:90]); return s.replace(old, new)

j = rd('assets/js/fx.js')
# ---------- pilulky ----------
a = j.index('  function pills() {'); b = j.index('  /* ---------- kurzor = 3D balónek')
j = j[:a] + r'''  function pills() {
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

''' + j[b:]
j = sub(j, '".am-pill.am-pill{border:0;border-radius:999px;color:#fff;', '".am-pill.am-pill{border:0;border-radius:999px;color:#fff;-webkit-text-stroke:0;', 'fx')

# ---------- kurzor: černobílý balónek, stužka = pružina (konec visí pod uzlíkem, max délka L) ----------
a = j.index('  function trail() {'); b = j.index('  /* ---------- velká karta (.fkpack)')
j = j[:a] + r'''  function trail() {
    if (RM || !FINE) return;
    var c = document.createElement("div"); c.className = "am-cur"; c.setAttribute("aria-hidden", "true");
    c.innerHTML = '<i class="am-bal"></i><i class="am-dot"></i>'; document.body.appendChild(c);
    var bal = c.firstChild, cv = document.createElement("canvas"); cv.className = "am-str"; cv.setAttribute("aria-hidden", "true"); document.body.appendChild(cv);
    var g = cv.getContext("2d"), dpr = 1, on = false, raf = 0, mx = -99, my = -99, px = -99, vx = 0, ang = 0, popped = false, alpha = 1, tmr = 0;
    var L = 22, tx = 0, ty = 0, tvx = 0, tvy = 0, F = [], box = null, HOT = "a,button,[data-pm],[role=button],label,summary,.tile,.best,.di-card";
    var COL = ["#ffffff", "#1a1a1a", "#d9d9e0", "#1a1a1a"];
    function size() { dpr = Math.min(devicePixelRatio || 1, 2); cv.width = Math.round(innerWidth * dpr); cv.height = Math.round(innerHeight * dpr); g.setTransform(dpr, 0, 0, dpr, 0, 0); box = null; }
    size(); addEventListener("resize", size);
    /* uzlík = spodek balónku po otočení kolem jeho středu (střed je přesně na hrotu myši) */
    function knot() { var r = ang * Math.PI / 180; return [mx - Math.sin(r) * 18, my + Math.cos(r) * 18]; }
    function hang() { var k = knot(); tx = k[0]; ty = k[1] + L; tvx = tvy = 0; }
    function show(v) { if (on === v) return; on = v; c.style.opacity = v ? "1" : "0"; cv.style.opacity = v ? "1" : "0"; document.documentElement.classList.toggle("am-nocur", v); }
    function kick() { if (!raf) raf = requestAnimationFrame(step); }
    addEventListener("pointermove", function (e) {
      if (e.pointerType && e.pointerType !== "mouse") { show(false); return; }
      mx = e.clientX; my = e.clientY; c.style.transform = "translate3d(" + mx + "px," + my + "px,0)";
      if (!on) { px = mx; ang = 0; hang(); show(true); }
      c.classList.toggle("hot", !!(e.target.closest && e.target.closest(HOT))); kick();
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
      bal.style.rotate = ang.toFixed(2) + "deg";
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
      if (alpha > 0) {
        var sx = popped ? tx : k[0], sy = popped ? ty - L : k[1], cx = sx + (tx - sx) * .2, cy = sy + L * .55;
        g.globalAlpha = alpha; g.lineCap = "round";
        [[3.6, "rgba(255,255,255,.9)"], [1.8, "#141414"]].forEach(function (w) {
          g.strokeStyle = w[1]; g.lineWidth = w[0]; g.beginPath(); g.moveTo(sx, sy); g.quadraticCurveTo(cx, cy, tx, ty); g.stroke(); });
        grow(sx, sy, 5); grow(tx, ty, 5); grow(cx, cy, 5);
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

''' + j[b:]
# vzhled balónku: bílý lesklý s černým obrysem (jako systémový kurzor)
j = sub(j, "radial-gradient(circle at 42% 38%,#FFA3CC,#F0428C 52%,#A8195A 100%);", "radial-gradient(circle at 42% 38%,#ffffff,#f1f1f4 55%,#c9c9d2 100%);", 'fx')
j = sub(j, "box-shadow:inset -4px -6px 8px rgba(90,0,40,.3),inset 2px 2px 4px rgba(255,255,255,.35),0 5px 10px rgba(30,20,60,.28);",
        "box-shadow:0 0 0 1.6px #141414,inset -4px -6px 8px rgba(0,0,0,.16),0 5px 10px rgba(0,0,0,.28);", 'fx')
j = sub(j, "background:#A8195A;clip-path:polygon(50% 0,100% 100%,0 100%)", "background:#141414;clip-path:polygon(50% 0,100% 100%,0 100%)", 'fx')
j = sub(j, ".am-dot{position:absolute;left:-3px;top:-3px;width:6px;height:6px;border-radius:50%;background:#1E2A44;",
        ".am-dot{position:absolute;left:-3px;top:-3px;width:6px;height:6px;border-radius:50%;background:#141414;box-shadow:0 0 0 1.5px #fff;", 'fx')
wr('assets/js/fx.js', j)

# ---------- hry: zvýraznění = nálepka v našem stylu (fialová pilulka, bílý lem, mírně natočená) ----------
h = rd('hry.html')
h = sub(h, ".pblock .pg-head .pg-note b{color:#fff;font-weight:900;padding-bottom:4px;background:linear-gradient(90deg,#FFD23F,#FF6B7A) no-repeat 0 100%/100% 5px;border-radius:2px;text-shadow:0 1px 0 rgba(43,28,96,.8),0 0 3px rgba(43,28,96,.85),0 0 16px rgba(255,210,63,.55)}",
        ".pblock .pg-head .pg-note b{display:inline-block;margin:6px 4px 2px;padding:5px 16px 6px;border-radius:999px;color:#fff;font-weight:900;font-family:'Baloo 2',sans-serif;letter-spacing:.01em;"
        "background:linear-gradient(140deg,#9B7BE0,#6B4FB4 55%,#4E3291);box-shadow:0 0 0 2.5px #fff,0 8px 18px rgba(43,28,96,.35);text-shadow:0 1px 2px rgba(0,0,0,.3);transform:rotate(-1.5deg)}"
        ".pblock .pg-head .pg-note b em{font-style:normal;color:#FFD23F}", 'hry')
h = sub(h, '<b>Výhodnější je balíček 4 her za 9 000 Kč</b>', '<b>Výhodnější je balíček 4 her za <em>9 000 Kč</em></b>', 'hry')
wr('hry.html', h)

for p in glob.glob(os.path.join(R, '*.html')):
    s = io.open(p, encoding='utf8', newline='').read(); o = s
    s = s.replace('fx.js?v=20261211f', 'fx.js?v=20261212a')
    if s != o: io.open(p, 'w', encoding='utf8', newline='').write(s)
print('ok')
