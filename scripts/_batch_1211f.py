# Dávka 2026-12-11 f: skleněná karta bez dvojího rámu a ikonky, náklon za kurzorem po celé obrazovce (bez hover poskoku),
# větší karty DJ v jedné řadě, čitelnější poznámka u her, fialová vlna bez rovné čáry, pilulky všude (fx.js), jemnější outline T-Rex,
# balónek: růžový, kratší silnější stužka s „follow the leader“ vazbou (neutrhne se)
import io, os, re, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(p): return io.open(os.path.join(R, p), encoding='utf8', newline='').read()
def wr(p, s): io.open(os.path.join(R, p), 'w', encoding='utf8', newline='').write(s)
def sub(s, old, new, p=''):
    n = s.count(old); assert n == 1, (p, n, old[:90]); return s.replace(old, new)

FK = '''<style>
/* 2026-12-11 f: velká karta – jedno sklo (bez druhého rámu, bez točícího lemu a ikonky), náklon řídí fx.js podle kurzoru po celé obrazovce */
.fkpack{border:0;border-radius:34px;cursor:pointer;
  background:linear-gradient(155deg,rgba(132,100,206,.78) 0%,rgba(78,52,150,.82) 55%,rgba(48,30,104,.86) 100%);
  -webkit-backdrop-filter:blur(18px) saturate(1.4);backdrop-filter:blur(18px) saturate(1.4);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.4),inset 0 0 0 1.5px rgba(255,255,255,.22),0 0 34px -6px rgba(var(--accs),.45),0 30px 70px -10px rgba(20,12,52,.45)}
.fkpack::after{display:none}
.fkpack::before{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;z-index:6;
  background:linear-gradient(115deg,rgba(255,255,255,.18) 0%,rgba(255,255,255,0) 34%,rgba(255,255,255,0) 70%,rgba(255,255,255,.08) 100%)}
.fkpack.in,.fkpack.in:hover{transform:perspective(1300px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg));
  box-shadow:inset 0 1px 0 rgba(255,255,255,.4),inset 0 0 0 1.5px rgba(255,255,255,.22),0 0 34px -6px rgba(var(--accs),.45),0 30px 70px -10px rgba(20,12,52,.45)}
.fkpack.in{transition:opacity .5s ease,transform .5s cubic-bezier(.2,.8,.2,1)}
.fkpack.in.tilting{transition:opacity .5s ease}
.fkpack.in:hover .fkrail img{transform:none}
.fkshots{border-right:0}
.fkbody::after{content:"Detail ↗";position:absolute;top:18px;right:18px;font:800 .74rem/1 'Baloo 2',sans-serif;letter-spacing:.06em;color:#fff;
  padding:7px 11px;border-radius:99px;background:rgba(255,255,255,.14);opacity:.85}
.fktag::before{content:none}
.fkpack h3{-webkit-text-stroke:0;text-shadow:0 2px 10px rgba(12,7,34,.55),0 0 18px rgba(var(--accs),.4)}
.fkprice{border:0;margin-top:18px;padding:14px 16px;border-radius:18px;background:rgba(12,7,34,.22)}
.fkprice b{-webkit-text-stroke:0}
.fkpack li{padding-left:30px}
.fkpack li::before{content:"✓";top:-.05em;width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font:900 .72rem/1 'Baloo 2',sans-serif;
  color:#2A1E52;background:rgb(var(--accs));text-shadow:none;box-shadow:0 0 10px rgba(var(--accs),.6)}
@media(min-width:901px){.fkshots{align-self:stretch}.fkrail,.fkrail figure{height:100%}.fkrail img{max-height:none;height:100%;min-height:440px}}
@media(max-width:900px){.fkbody::after{top:14px;right:14px}}
@media(prefers-reduced-motion:reduce){.fkpack.in,.fkpack.in:hover{transform:none}}
</style>'''
for p in ['malovani-na-oblicej.html', 'airbrush-malovani.html', 'avengers.html', 'fotokoutek.html', 'penova-party.html']:
    s = rd(p)
    m = re.findall(r'<style>\n/\* 2026-12-11: velká karta ve stylu skleněných balíčků DJ.*?</style>', s, re.S)
    assert len(m) == 1, p
    s = s.replace(m[0], FK); wr(p, s)

# ---------- ozvučení: větší karty, pořád 5 v řadě ----------
o = rd('ozvuceni.html')
o = sub(o, "  @media(min-width:1000px){.bsell-block .djc-row{display:grid;grid-template-columns:repeat(5,minmax(0,1fr))}}",
        "  @media(min-width:1000px){.bsell-block .djc-row{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:22px;position:relative;left:50%;width:min(1480px,calc(100vw - 64px));translate:-50% 0}}", 'ozv')
wr('ozvuceni.html', o)

# ---------- hry: větší poznámka, zvýraznění jako podtržení nadpisů (zlatá → korálová) ----------
h = rd('hry.html')
h = sub(h, ".pg-head .pg-note{display:block;max-width:640px;margin:12px auto 0;font:700 1.02rem/1.55 'Nunito',sans-serif;",
        ".pg-head .pg-note{display:block;max-width:700px;margin:14px auto 0;font:800 1.2rem/1.6 'Nunito',sans-serif;", 'hry')
h = sub(h, ".pg-head .pg-note b{color:#FFD23F;font-weight:800;padding:1px 9px;border-radius:9px;background:rgba(58,38,114,.72);box-shadow:0 0 0 1.5px rgba(255,255,255,.55);text-shadow:none}",
        ".pg-head .pg-note b{color:#fff;font-weight:900;padding-bottom:4px;background:linear-gradient(90deg,#FFD23F,#FF6B7A) no-repeat 0 100%/100% 4px;border-radius:2px}", 'hry')
wr('hry.html', h)

# ---------- fialová vlna (.wv-out): vrstvy světla/stínu od hrany vlny, ne od vnitřní hrany sekce ----------
w = rd('assets/css/waves.css')
w = w.rstrip('\n') + '\n.baleni.wv.wv-out::before{top:calc(var(--wv-h) / -2)}.baleni.wv.wv-out::after{bottom:calc(var(--wv-h) / -2)}\n'
wr('assets/css/waves.css', w)

# ---------- T-Rex: jemnější bílý outline, hroty hvězdy neořezané ----------
t = rd('trex.html')
t = sub(t, ".tx-roarbtn{box-shadow:0 0 0 3px #FFD23F,0 0 0 6px #fff,0 0 18px rgba(255,210,63,.45);", ".tx-roarbtn{box-shadow:0 0 0 3px #FFD23F,0 0 0 4.5px rgba(255,255,255,.7),0 0 18px rgba(255,210,63,.45);", 'trex')
t = sub(t, "filter:drop-shadow(2.5px 0 0 #fff) drop-shadow(-2.5px 0 0 #fff) drop-shadow(0 2.5px 0 #fff) drop-shadow(0 -2.5px 0 #fff)}",
        "filter:drop-shadow(1.4px 0 0 rgba(255,255,255,.8)) drop-shadow(-1.4px 0 0 rgba(255,255,255,.8)) drop-shadow(0 1.4px 0 rgba(255,255,255,.8)) drop-shadow(0 -1.4px 0 rgba(255,255,255,.8))}", 'trex')
t = sub(t, ".tx-boom::before{inset:0;background:#1E2A44}", ".tx-boom::before{inset:-2px;background:#1E2A44}", 'trex')
wr('trex.html', t)

# ---------- fx.js ----------
j = rd('assets/js/fx.js')
# balónek: růžový, střed otáčení = střed (sedí se stužkou)
j = sub(j, "transform-origin:50% 100%;\" +", "transform-origin:50% 50%;\" +", 'fx')
j = sub(j, "radial-gradient(circle at 42% 38%,#FFE58A,#F5BD2E 52%,#C98A08 100%);", "radial-gradient(circle at 42% 38%,#FFA3CC,#F0428C 52%,#A8195A 100%);", 'fx')
j = sub(j, "inset -4px -6px 8px rgba(120,60,0,.28)", "inset -4px -6px 8px rgba(90,0,40,.3)", 'fx')
j = sub(j, "background:#C98A08;clip-path:polygon(50% 0,100% 100%,0 100%)", "background:#A8195A;clip-path:polygon(50% 0,100% 100%,0 100%)", 'fx')
j = sub(j, 'var COL = ["#FFD23F", "#F5BD2E", "#FFE58A", "#C98A08"];', 'var COL = ["#F0428C", "#FFA3CC", "#D02A74", "#FFD23F"];', 'fx')
# stužka: kratší, silnější, nikdy se neutrhne
j = sub(j, "var N = 9, SEG = 6,", "var N = 6, SEG = 4.5,", 'fx')
j = sub(j, "function knot() { var r = ang * Math.PI / 180; return [mx - Math.sin(r) * 17, my + Math.cos(r) * 17]; }",
        "function knot() { var r = ang * Math.PI / 180; return [mx - Math.sin(r) * 19, my + 0.5 + Math.cos(r) * 19]; }", 'fx')
j = sub(j, 'if (!on) { px = mx; py = my; hang(); show(true); }', 'if (!on) { px = mx; py = my; ang = 0; hang(); show(true); }', 'fx')
j = sub(j, "var dx = (p.x - p.ox) * .93, dy = (p.y - p.oy) * .93; p.ox = p.x; p.oy = p.y; p.x += dx; p.y += dy + (popped ? .6 : .32);",
        "var dx = (p.x - p.ox) * .88, dy = (p.y - p.oy) * .88; p.ox = p.x; p.oy = p.y; p.x += dx; p.y += dy + (popped ? .6 : .45);", 'fx')
old_c = "      for (var it = 0; it < 4; it++) for (i = 1; i < N; i++) { var A = P[i - 1], B = P[i], ddx = B.x - A.x, ddy = B.y - A.y, d = Math.hypot(ddx, ddy) || 1, df = (d - SEG) / d;\n        if (i === 1 && !popped) { B.x -= ddx * df; B.y -= ddy * df; } else { A.x += ddx * df * .5; A.y += ddy * df * .5; B.x -= ddx * df * .5; B.y -= ddy * df * .5; } }"
new_c = "      /* follow-the-leader: každý článek přesně SEG od předchozího → stužka drží na uzlíku a nenatahuje se */\n      for (i = 1; i < N; i++) { var A = P[i - 1], B = P[i], ddx = B.x - A.x, ddy = B.y - A.y, d = Math.hypot(ddx, ddy) || 1; B.x = A.x + ddx / d * SEG; B.y = A.y + ddy / d * SEG; }"
j = sub(j, old_c, new_c, 'fx')
j = sub(j, 'g.globalAlpha = alpha; g.strokeStyle = "rgba(30,42,68,.6)"; g.lineWidth = 1.4; g.lineCap = "round"; g.beginPath(); g.moveTo(P[0].x, P[0].y);\n        for (i = 1; i < N - 1; i++) g.quadraticCurveTo(P[i].x, P[i].y, (P[i].x + P[i + 1].x) / 2, (P[i].y + P[i + 1].y) / 2);\n        g.lineTo(P[N - 1].x, P[N - 1].y); g.stroke();',
        'g.globalAlpha = alpha; g.lineCap = "round"; g.lineJoin = "round";\n        var rib = function (w, col) { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); g.moveTo(P[0].x, P[0].y);\n          for (i = 1; i < N - 1; i++) g.quadraticCurveTo(P[i].x, P[i].y, (P[i].x + P[i + 1].x) / 2, (P[i].y + P[i + 1].y) / 2);\n          g.lineTo(P[N - 1].x, P[N - 1].y); g.stroke(); };\n        rib(3.4, "rgba(90,10,48,.85)"); rib(1.8, "#F25C9C"); g.save(); g.translate(-.6, -.6); rib(.7, "rgba(255,255,255,.6)"); g.restore();', 'fx')
# náklon karty: za kurzorem po celé obrazovce, jen když je karta vidět
a = j.index('  /* ---------- velká karta (.fkpack)'); b = j.index('  /* ---------- lightbox:')
j = j[:a] + r'''  /* ---------- velká karta (.fkpack): otáčí se za kurzorem kdekoli na obrazovce (±4°), mimo obrazovku se vypne ---------- */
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

''' + j[b:]
# pilulky ve stylu balíčků: úvod (nejoblíbenější, TOP, novinka, bestseller), hrady, DJ, otevřené karty
a = j.index('  /* ---------- kurzor = 3D balónek')
j = j[:a] + r'''  /* ---------- pilulky (styl z balíčků): barva podle balíčku / významu, bílý lem, mírné dýchání ---------- */
  function pills() {
    var SEL = ".flag,.badge,.btag,.pbadge,.di-badge,.pm-badge";
    function paint(el) {
      var t = (el.textContent || "").toUpperCase(), k = el.closest(".t-start") ? "start" : el.closest(".t-plus") ? "plus" : el.closest(".t-max") ? "max" : "";
      if (!k) k = /START|V BALÍČKU|ZDARMA/.test(t) ? "start" : /PLUS|SVATB/.test(t) ? "plus" : /NOVINKA|NEJMENŠÍ/.test(t) ? "blue" : "max";
      el.classList.remove("c-start", "c-plus", "c-max", "c-blue"); el.classList.add("am-pill", "c-" + k);
    }
    $$(SEL).forEach(paint);
    var pm = $(".pm-badge");
    if (pm) new MutationObserver(function () { paint(pm); }).observe(pm, { childList: true, characterData: true, subtree: true });
    else new MutationObserver(function (ms, ob) { var b = $(".pm-badge"); if (b) { ob.disconnect(); paint(b); new MutationObserver(function () { paint(b); }).observe(b, { childList: true, characterData: true, subtree: true }); } }).observe(document.body, { childList: true });
  }

''' + j[a:]
j = sub(j, '      ".gal-track.am-sl,', r'''      ".am-pill.am-pill{border:0;border-radius:999px;color:#fff;box-shadow:0 0 0 2px #fff,0 6px 16px rgba(14,9,36,.4);text-shadow:0 1px 2px rgba(0,0,0,.35);animation:amPill 2.6s ease-in-out infinite}" +
      ".am-pill.c-start{background:linear-gradient(140deg,#FFB547,#E2760F 60%,#B44708)}.am-pill.c-plus{background:linear-gradient(140deg,#C9B8F5,#7E5FC7 55%,#4E3291)}" +
      ".am-pill.c-max{background:linear-gradient(140deg,#FFF0A8,#F2C23A 45%,#B98208);color:#3A2600;text-shadow:0 1px 0 rgba(255,255,255,.45)}.am-pill.c-blue{background:linear-gradient(140deg,#A6DEFF,#38B6FF 50%,#1F7FC9)}" +
      "@keyframes amPill{0%,100%{scale:1}50%{scale:1.06}}@media(prefers-reduced-motion:reduce){.am-pill.am-pill{animation:none}}" +
      ".gal-track.am-sl,''', 'fx')
j = sub(j, 'function boot() { css(); trail(); lightbox(); tilt(); dino(start); }', 'function boot() { css(); trail(); lightbox(); tilt(); pills(); dino(start); }', 'fx')
wr('assets/js/fx.js', j)

for p in glob.glob(os.path.join(R, '*.html')):
    s = io.open(p, encoding='utf8', newline='').read(); o2 = s
    s = s.replace('fx.js?v=20261211c', 'fx.js?v=20261211f').replace('waves.css?v=20261211c', 'waves.css?v=20261211f')
    if s != o2: io.open(p, 'w', encoding='utf8', newline='').write(s)
print('ok')
