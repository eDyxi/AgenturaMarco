# Dávka 2026-12-12 b: DJ karty (5 v řadě až od 1200 px, pod tím 3+2, pilulka uvnitř karty), maskoti: 3 karty služeb se otevírají
# (pmodal + fotky z archivu akcí), balónek: stužka je SVG uvnitř balónku (vždy na uzlíku), víc textury latexu
import io, os, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(p): return io.open(os.path.join(R, p), encoding='utf8', newline='').read()
def wr(p, s): io.open(os.path.join(R, p), 'w', encoding='utf8', newline='').write(s)
def sub(s, old, new, p=''):
    n = s.count(old); assert n == 1, (p, n, old[:90]); return s.replace(old, new)

# ---------- ozvučení ----------
o = rd('ozvuceni.html')
o = sub(o, "  @media(min-width:1000px){.bsell-block .djc-row{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:22px;position:relative;left:50%;width:min(1480px,calc(100vw - 64px));translate:-50% 0}}",
"""  @media(min-width:1200px){.bsell-block .djc-row{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:22px;position:relative;left:50%;width:min(1480px,calc(100vw - 96px));translate:-50% 0}}
  @media(min-width:1000px) and (max-width:1199px){.bsell-block .djc-row{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:20px}
    .bsell-block .djc{grid-column:span 2}.bsell-block .djc.p4{grid-column:2/span 2}.bsell-block .djc.p5{grid-column:4/span 2}}
  .djc .pbadge{max-width:calc(100% - 28px);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}""", 'ozv')
wr('ozvuceni.html', o)

# ---------- maskoti: karty služeb se otevírají ----------
m = rd('maskoti.html')
CARDS = {
 'maskoti-show': ('sh-show', 6, 'Dva maskoti podle výběru|Klaun moderátor|Tance, soutěže a odměny|Focení s dětmi|Délka 45–60 minut', 'Show', '240,200,107'),
 'maskoti-karneval': ('sh-karneval', 4, 'Klaun moderátor uvádí celou akci|Promenáda masek|Dva maskoti|Soutěže a sladké odměny|Délka 2–3 hodiny', 'Karneval', '195,171,232'),
 'maskoti-pochod': ('sh-pochod', 6, 'Průvod po náměstí nebo městě|Postavy chodí mezi lidmi|Focení s dětmi|Cena za maskota a hodinu', 'Průvod', '169,207,240'),
}
for item, (pre, n, lst, badge, neon) in CARDS.items():
    key = f'svc-{pre.split("-")[1]}'
    gal = ','.join([f'assets/maskoti/{key}.webp'] + [f'assets/maskoti/{pre}-{i:02d}.webp' for i in range(1, n + 1)])
    m = sub(m, f'<article class="mask-card" data-kk-item="{item}"',
            f'<article class="mask-card" data-pm data-pm-neon="{neon}" data-pm-badge="{badge}" data-pm-list="{lst}" data-gal="{gal}" data-kk-item="{item}"', item)
m = sub(m, '<link rel="stylesheet" href="assets/css/footer.css', '<link rel="stylesheet" href="assets/css/pmodal.css?v=20261025c">\n<link rel="stylesheet" href="assets/css/footer.css', 'mask')
m = sub(m, '<script src="assets/js/fx.js?v=20261212b"', '<script src="assets/js/pmodal.js?v=20261125a" defer></script>\n<script src="assets/js/fx.js?v=20261212b"', 'mask')
wr('maskoti.html', m)

# ---------- fx.js: balónek ----------
j = rd('assets/js/fx.js')
# textura latexu: lesk, odlesk okraje, tmavší spodek, světlý proužek
j = sub(j, "background:radial-gradient(circle at 31% 27%,rgba(255,255,255,.95) 0 9%,rgba(255,255,255,0) 22%),radial-gradient(circle at 42% 38%,#ffffff,#f1f1f4 55%,#c9c9d2 100%);",
        "background:radial-gradient(ellipse 24% 30% at 30% 25%,#fff 0,rgba(255,255,255,.9) 35%,rgba(255,255,255,0) 72%),radial-gradient(ellipse 18% 12% at 66% 74%,rgba(255,255,255,.75),rgba(255,255,255,0) 80%),radial-gradient(circle at 40% 34%,#fdfdff 0,#e6e6ee 42%,#b4b4c2 78%,#7d7d8c 100%);", 'fx')
j = sub(j, "box-shadow:0 0 0 1.6px #141414,inset -4px -6px 8px rgba(0,0,0,.16),0 5px 10px rgba(0,0,0,.28);",
        "box-shadow:0 0 0 1.6px #141414,inset -5px -7px 9px rgba(0,0,0,.22),inset 3px 2px 5px rgba(255,255,255,.85),0 6px 11px rgba(0,0,0,.3);", 'fx')
j = sub(j, "\".am-bal::after{", "\".am-bal::before{content:'';position:absolute;left:5px;top:5px;width:7px;height:11px;border-radius:50%;border-left:2px solid rgba(255,255,255,.95);rotate:16deg}\" +\n      \".am-bal::after{", 'fx')
j = sub(j, '.am-cur.hot .am-bal{scale:1.15}', '', 'fx')
j = sub(j, "transition:opacity .15s,scale .45s cubic-bezier(.3,1.7,.5,1)}", "transition:opacity .15s,scale .45s cubic-bezier(.3,1.7,.5,1)}.am-rib{position:absolute;left:0;top:0;width:24px;height:29px;overflow:visible;pointer-events:none}", 'fx')
j = sub(j, "c.innerHTML = '<i class=\"am-bal\"></i><i class=\"am-dot\"></i>'; document.body.appendChild(c);\n    var bal = c.firstChild, cv",
        "c.innerHTML = '<i class=\"am-bal\"><svg class=\"am-rib\" viewBox=\"0 0 24 29\"><path fill=\"none\" stroke=\"rgba(255,255,255,.9)\" stroke-width=\"3.6\" stroke-linecap=\"round\"/><path fill=\"none\" stroke=\"#141414\" stroke-width=\"1.8\" stroke-linecap=\"round\"/></svg></i><i class=\"am-dot\"></i>'; document.body.appendChild(c);\n    var bal = c.firstChild, ribs = bal.querySelectorAll(\"path\"), sc = 1, hot = false, cv", 'fx')
j = sub(j, "function knot() { var r = ang * Math.PI / 180; return [mx - Math.sin(r) * 18, my + Math.cos(r) * 18]; }",
        "function knot() { var r = ang * Math.PI / 180, d = 18.5 * sc; return [mx - Math.sin(r) * d, my + .5 + Math.cos(r) * d]; }", 'fx')
j = sub(j, 'c.classList.toggle("hot", !!(e.target.closest && e.target.closest(HOT))); kick();\n    }, { passive: true });\n    document.addEventListener("mouseout", function (e) { if (!e.relatedTarget) show(false); });\n    addEventListener("blur", function () { show(false); });\n    addEventListener("pointerdown", function (e) {\n      if (e.pointerType && e.pointerType !== "mouse") return;\n      popped = true; c.classList.remove("inf"); c.classList.add("pop");\n      for (var i = 0; i < 9; i++) { var a = i / 9 * 6.283 + Math.random() * .5, s = 2.4',
        'hot = !!(e.target.closest && e.target.closest(HOT)); kick();\n    }, { passive: true });\n    document.addEventListener("mouseout", function (e) { if (!e.relatedTarget) show(false); });\n    addEventListener("blur", function () { show(false); });\n    addEventListener("pointerdown", function (e) {\n      if (e.pointerType && e.pointerType !== "mouse") return;\n      popped = true; c.classList.remove("inf"); c.classList.add("pop");\n      for (var i = 0; i < 9; i++) { var a = i / 9 * 6.283 + Math.random() * .5, s = 2.4', 'fx')
j = sub(j, '      bal.style.rotate = ang.toFixed(2) + "deg";\n      var k = knot();',
        '      var ts = hot ? 1.12 : 1; sc += (ts - sc) * .25; if (Math.abs(ts - sc) > .002) moving = true;\n      bal.style.transform = "rotate(" + ang.toFixed(2) + "deg) scale(" + sc.toFixed(3) + ")";\n      var k = knot();', 'fx')
# kreslení stužky: SVG uvnitř balónku – začátek pevně na uzlíku (12,33), konec přepočtený do souřadnic balónku
old = j[j.index('      if (alpha > 0) {\n        var sx = popped'):j.index('      F = F.filter(')]
new = '''      if (!popped) {
        var r = -ang * Math.PI / 180, wx = tx - mx, wy = ty - (my + .5), lx = (wx * Math.cos(r) - wy * Math.sin(r)) / sc + 12, ly = (wx * Math.sin(r) + wy * Math.cos(r)) / sc + 14.5;
        var d2 = "M12 33Q" + (12 + (lx - 12) * .2).toFixed(1) + " " + (33 + (ly - 33) * .55).toFixed(1) + " " + lx.toFixed(1) + " " + ly.toFixed(1);
        ribs[0].setAttribute("d", d2); ribs[1].setAttribute("d", d2);
      }
'''
j = j.replace(old, new)
wr('assets/js/fx.js', j)

for p in glob.glob(os.path.join(R, '*.html')):
    s = io.open(p, encoding='utf8', newline='').read(); o2 = s
    s = s.replace('fx.js?v=20261212b', 'fx.js?v=20261212c')
    if s != o2: io.open(p, 'w', encoding='utf8', newline='').write(s)
print('ok')
