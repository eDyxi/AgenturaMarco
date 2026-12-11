# Dávka 2026-12-11 c (2/2): velká karta (fkpack) ve stylu iOS glass + jemný 3D náklon + klik = detail (pmodal);
# kurzor = 3D balónek se stužkou (verlet fyzika), klik = prasknutí a znovu nafouknutí.
import io, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(p): return io.open(os.path.join(R, p), encoding='utf8', newline='').read()
def wr(p, s): io.open(os.path.join(R, p), 'w', encoding='utf8', newline='').write(s)
def sub(s, old, new, p=''):
    n = s.count(old); assert n == 1, (p, n, old[:90]); return s.replace(old, new)

FK = '''<style>
/* 2026-12-11: velká karta ve stylu skleněných balíčků DJ – tenký světlý lem + barevná záře, skleněný panel s textem,
   ikonka u štítku, fajfky v kolečku, jemný 3D náklon za kurzorem, klik na kartu otevře detail */
.fkpack{border:0;border-radius:34px;background:linear-gradient(155deg,#5E45A8 0%,#3B2875 55%,#2A1B58 100%);cursor:pointer;
  box-shadow:0 0 0 2px rgba(255,255,255,.3),0 0 0 7px rgba(var(--accs),.5),0 0 34px rgba(var(--accs),.26),0 30px 70px rgba(20,12,52,.42)}
.fkpack::after{inset:-7px;border-radius:41px;padding:7px}
.fkpack.in{transform:perspective(1300px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg));transition:opacity .5s ease,transform .5s cubic-bezier(.2,.8,.2,1),box-shadow .34s ease}
.fkpack.in:hover{transform:perspective(1300px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg)) translateY(-4px)}
.fkpack.in.tilting{transition:opacity .5s ease,box-shadow .34s ease}
.fkshots{border-right:0}
.fkbody{margin:14px 14px 14px 0;border-radius:24px;background:linear-gradient(160deg,rgba(255,255,255,.15),rgba(255,255,255,.04));
  box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.26),inset 0 1px 0 rgba(255,255,255,.4)}
.fkbody::after{content:"Detail ↗";position:absolute;top:18px;right:18px;font:800 .74rem/1 'Baloo 2',sans-serif;letter-spacing:.06em;color:#fff;
  padding:7px 11px;border-radius:99px;background:rgba(255,255,255,.14);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.55);opacity:.85;transition:opacity .2s,transform .2s}
.fkpack:hover .fkbody::after{opacity:1;transform:translate(2px,-2px)}
.fktag{display:inline-flex;align-items:center;gap:8px}
.fktag::before{content:"✦";display:grid;place-items:center;width:22px;height:22px;border-radius:7px;font-size:.8rem;letter-spacing:0;
  background:linear-gradient(140deg,#FFE27A,#F2B52C);color:#3A2600;text-shadow:none;box-shadow:inset 0 0 0 1px rgba(255,255,255,.5)}
.fkpack h3{-webkit-text-stroke:0;text-shadow:0 2px 10px rgba(12,7,34,.55),0 0 18px rgba(var(--accs),.4)}
.fkprice{border:0;margin-top:18px;padding:14px 16px;border-radius:18px;background:rgba(12,7,34,.28);box-shadow:inset 0 0 0 1.5px rgba(var(--accs),.45)}
.fkprice b{-webkit-text-stroke:0}
.fkpack li{padding-left:30px}
.fkpack li::before{content:"✓";top:-.05em;width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font:900 .72rem/1 'Baloo 2',sans-serif;
  color:#2A1E52;background:rgb(var(--accs));text-shadow:none;box-shadow:0 0 10px rgba(var(--accs),.6)}
@media(max-width:900px){.fkbody{margin:0 12px 12px}.fkbody::after{top:14px;right:14px}}
@media(prefers-reduced-motion:reduce){.fkpack.in,.fkpack.in:hover{transform:none}.fkbody::after{transition:none}}
</style>
<link rel="stylesheet" href="assets/css/pmodal.css?v=20261025c">
</head>'''
for p in ['malovani-na-oblicej.html', 'airbrush-malovani.html', 'avengers.html', 'fotokoutek.html', 'penova-party.html']:
    s = rd(p)
    s = sub(s, '</head>', FK, p)
    s = sub(s, '<article class="fkpack" id="fkPack" ', '<article class="fkpack" id="fkPack" data-pm data-pm-neon="240,200,107" ', p)
    s = sub(s, '<script src="assets/js/fx.js?v=20261211b"', '<script src="assets/js/pmodal.js?v=20261125a" defer></script>\n<script src="assets/js/fx.js?v=20261211b"', p)
    wr(p, s)

# ---------- fx.js ----------
j = rd('assets/js/fx.js')
a = j.index('      ".am-cur{'); b = j.index('.am-cur.dn .d{transform:scale(.5)}" +') + len('.am-cur.dn .d{transform:scale(.5)}" +')
j = j[:a] + r'''      ".am-cur{position:fixed;left:0;top:0;z-index:2147483600;pointer-events:none;opacity:0;transition:opacity .2s;will-change:transform}" +
      ".am-bal{position:absolute;left:-12px;top:-14px;width:24px;height:29px;border-radius:50% 50% 47% 47%/56% 56% 44% 44%;transform-origin:50% 100%;" +
        "background:radial-gradient(circle at 31% 27%,rgba(255,255,255,.95) 0 9%,rgba(255,255,255,0) 22%),radial-gradient(circle at 42% 38%,#FFE58A,#F5BD2E 52%,#C98A08 100%);" +
        "box-shadow:inset -4px -6px 8px rgba(120,60,0,.28),inset 2px 2px 4px rgba(255,255,255,.35),0 5px 10px rgba(30,20,60,.28);transition:opacity .15s,scale .45s cubic-bezier(.3,1.7,.5,1)}" +
      ".am-bal::after{content:'';position:absolute;left:50%;bottom:-4px;width:7px;height:5px;translate:-50% 0;background:#C98A08;clip-path:polygon(50% 0,100% 100%,0 100%)}" +
      ".am-dot{position:absolute;left:-3px;top:-3px;width:6px;height:6px;border-radius:50%;background:#1E2A44;opacity:0;transition:opacity .15s}" +
      ".am-cur.hot .am-bal{scale:1.15}.am-cur.pop .am-bal{opacity:0;scale:1.8;transition:opacity .09s,scale .09s}.am-cur.pop .am-dot{opacity:1}" +
      ".am-cur.inf .am-bal{scale:.15;transition:none}" +
      ".am-str{position:fixed;inset:0;width:100%;height:100%;z-index:2147483599;pointer-events:none}" +''' + j[b:]
a = j.index('  /* ---------- kurzor: žlutá tečka'); b = j.index('  /* ---------- lightbox:')
j = j[:a] + r'''  /* ---------- kurzor = 3D balónek se stužkou. Balónek sedí přesně na myši (pozice se zapisuje hned v pointermove), náklon podle
     rychlosti, stužka = řetízek bodů (verlet: setrvačnost + gravitace), kreslí se do canvasu jen když se hýbe.
     Klik = balónek praskne (úlomky), stužka spadne, po 0,65 s se balónek znovu nafoukne. ---------- */
  function trail() {
    if (RM || !FINE) return;
    var c = document.createElement("div"); c.className = "am-cur"; c.setAttribute("aria-hidden", "true");
    c.innerHTML = '<i class="am-bal"></i><i class="am-dot"></i>'; document.body.appendChild(c);
    var bal = c.firstChild, cv = document.createElement("canvas"); cv.className = "am-str"; cv.setAttribute("aria-hidden", "true"); document.body.appendChild(cv);
    var g = cv.getContext("2d"), dpr = 1, on = false, raf = 0, mx = -99, my = -99, px = -99, py = -99, vx = 0, ang = 0, popped = false, alpha = 1, tmr = 0;
    var N = 9, SEG = 6, P = [], F = [], box = null, HOT = "a,button,[data-pm],[role=button],label,summary,.tile,.best,.di-card";
    var COL = ["#FFD23F", "#F5BD2E", "#FFE58A", "#C98A08"];
    function size() { dpr = Math.min(devicePixelRatio || 1, 2); cv.width = innerWidth * dpr; cv.height = innerHeight * dpr; g.setTransform(dpr, 0, 0, dpr, 0, 0); box = null; }
    size(); addEventListener("resize", size);
    function knot() { var r = ang * Math.PI / 180; return [mx - Math.sin(r) * 17, my + Math.cos(r) * 17]; }
    function hang() { var k = knot(); P = []; for (var i = 0; i < N; i++) P.push({ x: k[0], y: k[1] + i * SEG, ox: k[0], oy: k[1] + i * SEG }); }
    function show(v) { if (on === v) return; on = v; c.style.opacity = v ? "1" : "0"; cv.style.opacity = v ? "1" : "0"; document.documentElement.classList.toggle("am-nocur", v); }
    function kick() { if (!raf) raf = requestAnimationFrame(step); }
    addEventListener("pointermove", function (e) {
      if (e.pointerType && e.pointerType !== "mouse") { show(false); return; }
      mx = e.clientX; my = e.clientY; c.style.transform = "translate3d(" + mx + "px," + my + "px,0)";
      if (!on) { px = mx; py = my; hang(); show(true); }
      c.classList.toggle("hot", !!(e.target.closest && e.target.closest(HOT))); kick();
    }, { passive: true });
    document.addEventListener("mouseout", function (e) { if (!e.relatedTarget) show(false); });
    addEventListener("blur", function () { show(false); });
    addEventListener("pointerdown", function (e) {
      if (e.pointerType && e.pointerType !== "mouse") return;
      popped = true; c.classList.remove("inf"); c.classList.add("pop");
      for (var i = 0; i < 9; i++) { var a = i / 9 * 6.283 + Math.random() * .5, s = 2.6 + Math.random() * 2.4;
        F.push({ x: mx, y: my, vx: Math.cos(a) * s, vy: Math.sin(a) * s - 1, r: Math.random() * 6, vr: (Math.random() - .5) * .5, t: 0, c: COL[i % COL.length] }); }
      F.push({ ring: 1, x: mx, y: my, t: 0 });
      clearTimeout(tmr); tmr = setTimeout(function () {          /* znovu nafouknout */
        popped = false; alpha = 1; hang(); c.classList.remove("pop"); c.classList.add("inf");
        requestAnimationFrame(function () { requestAnimationFrame(function () { c.classList.remove("inf"); }); }); kick();
      }, 650);
      kick();
    }, { passive: true });
    function step() {
      raf = 0; var moving = false;
      vx = vx * .8 + (mx - px) * .2; px = mx; py = my;
      var ta = Math.max(-26, Math.min(26, -vx * 2.4)); ang += (ta - ang) * .18;
      if (Math.abs(ta - ang) > .05 || Math.abs(vx) > .05) moving = true;
      bal.style.rotate = ang.toFixed(2) + "deg";
      /* stužka */
      if (popped) alpha = Math.max(0, alpha - .045);
      var k = knot();
      for (var i = 0; i < N; i++) { var p = P[i];
        if (i === 0 && !popped) { p.ox = p.x; p.oy = p.y; p.x = k[0]; p.y = k[1]; continue; }
        var dx = (p.x - p.ox) * .93, dy = (p.y - p.oy) * .93; p.ox = p.x; p.oy = p.y; p.x += dx; p.y += dy + (popped ? .6 : .32);
        if (Math.abs(dx) + Math.abs(dy) > .06) moving = true; }
      for (var it = 0; it < 4; it++) for (i = 1; i < N; i++) { var A = P[i - 1], B = P[i], ddx = B.x - A.x, ddy = B.y - A.y, d = Math.hypot(ddx, ddy) || 1, df = (d - SEG) / d;
        if (i === 1 && !popped) { B.x -= ddx * df; B.y -= ddy * df; } else { A.x += ddx * df * .5; A.y += ddy * df * .5; B.x -= ddx * df * .5; B.y -= ddy * df * .5; } }
      if (box) g.clearRect(box[0], box[1], box[2] - box[0], box[3] - box[1]);
      var x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      function grow(x, y, m) { x0 = Math.min(x0, x - m); y0 = Math.min(y0, y - m); x1 = Math.max(x1, x + m); y1 = Math.max(y1, y + m); }
      if (alpha > 0) {
        g.globalAlpha = alpha; g.strokeStyle = "rgba(30,42,68,.6)"; g.lineWidth = 1.4; g.lineCap = "round"; g.beginPath(); g.moveTo(P[0].x, P[0].y);
        for (i = 1; i < N - 1; i++) g.quadraticCurveTo(P[i].x, P[i].y, (P[i].x + P[i + 1].x) / 2, (P[i].y + P[i + 1].y) / 2);
        g.lineTo(P[N - 1].x, P[N - 1].y); g.stroke(); P.forEach(function (q) { grow(q.x, q.y, 4); }); if (popped) moving = true;
      }
      F = F.filter(function (f) { return (f.t += 1 / 28) < 1; });
      F.forEach(function (f) {
        g.globalAlpha = 1 - f.t;
        if (f.ring) { var rr = 6 + f.t * 26; g.strokeStyle = "#FFD23F"; g.lineWidth = 2.5 * (1 - f.t) + .5; g.beginPath(); g.arc(f.x, f.y, rr, 0, 6.283); g.stroke(); grow(f.x, f.y, rr + 4); return; }
        f.vy += .22; f.x += f.vx; f.y += f.vy; f.r += f.vr;
        g.save(); g.translate(f.x, f.y); g.rotate(f.r); g.fillStyle = f.c; g.beginPath(); g.moveTo(-4, -2); g.quadraticCurveTo(0, -5, 4, -2); g.lineTo(2, 3); g.lineTo(-3, 2); g.closePath(); g.fill(); g.restore();
        grow(f.x, f.y, 8);
      });
      g.globalAlpha = 1; box = x0 < 1e9 ? [x0, y0, x1, y1] : null;
      if (moving || F.length) raf = requestAnimationFrame(step);
    }
    document.addEventListener("visibilitychange", function () { if (document.hidden && raf) { cancelAnimationFrame(raf); raf = 0; } });
  }

  /* ---------- velká karta (.fkpack): jemný 3D náklon za kurzorem (max ±3,5°) ---------- */
  function tilt() {
    if (RM || !FINE) return;
    $$(".fkpack").forEach(function (el) {
      var raf = 0, tx = 0, ty = 0, cx = 0, cy = 0;
      function step() { cx += (tx - cx) * .12; cy += (ty - cy) * .12; el.style.setProperty("--ry", cx.toFixed(2) + "deg"); el.style.setProperty("--rx", cy.toFixed(2) + "deg");
        if (Math.abs(tx - cx) > .02 || Math.abs(ty - cy) > .02) raf = requestAnimationFrame(step); else { raf = 0; if (!tx && !ty) el.classList.remove("tilting"); } }
      el.addEventListener("pointermove", function (e) { if (e.pointerType !== "mouse") return; var r = el.getBoundingClientRect();
        tx = ((e.clientX - r.left) / r.width - .5) * 7; ty = -((e.clientY - r.top) / r.height - .5) * 5; el.classList.add("tilting"); if (!raf) raf = requestAnimationFrame(step); });
      el.addEventListener("pointerleave", function () { tx = ty = 0; if (!raf) raf = requestAnimationFrame(step); });
    });
  }

''' + j[b:]
j = sub(j, 'function boot() { css(); trail(); lightbox(); dino(start); }', 'function boot() { css(); trail(); lightbox(); tilt(); dino(start); }', 'fx')
wr('assets/js/fx.js', j)

import glob
for p in glob.glob(os.path.join(R, '*.html')):
    s = io.open(p, encoding='utf8', newline='').read(); o = s
    s = s.replace('fx.js?v=20261211b', 'fx.js?v=20261211c')
    if s != o: io.open(p, 'w', encoding='utf8', newline='').write(s)
print('ok')
