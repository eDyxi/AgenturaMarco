# Dávka 2026-12-11 b: ROAR/BOOM outline+dech, spodní listy z boků, bílý outline „Přidat do poptávky“, CTA poptávky rozlišené,
# lightbox s křížkem, měkký levý okraj karuselů, jednoduchý kurzor, glow vln bez ořezu, 3D oranžová vlna na indexu.
import io, os, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(p): return io.open(os.path.join(R, p), encoding='utf8', newline='').read()
def wr(p, s): io.open(os.path.join(R, p), 'w', encoding='utf8', newline='').write(s)
def sub(s, old, new, p=''):
    n = s.count(old); assert n == 1, (p, n, old[:80]); return s.replace(old, new)

# ---------- trex.html ----------
t = rd('trex.html')
t = sub(t, '.l2 .bl{--x:-3%;--y:97%}.l2 .br{--x:103%;--y:98%}', '.l2 .bl{--x:-3%;--y:74%}.l2 .br{--x:103%;--y:70%}', 'trex')
t = sub(t, '.l1 .bl{--x:-1%;--y:104%}.l1 .br{--x:101%;--y:104%}', '.l1 .bl{--x:-3%;--y:82%}.l1 .br{--x:103%;--y:86%}', 'trex')
t = sub(t, '<svg class="lf bl" style="--r:-38deg">', '<svg class="lf bl" style="--r:-18deg">', 'trex')
t = sub(t, '<svg class="lf br" style="--r:218deg">', '<svg class="lf br" style="--r:198deg">', 'trex')
t = sub(t, '<svg class="lf bl" style="--r:-52deg">', '<svg class="lf bl" style="--r:-26deg">', 'trex')
t = sub(t, '<svg class="lf br" style="--r:232deg">', '<svg class="lf br" style="--r:208deg">', 'trex')
t = sub(t, '.tx-roarbtn:hover{transform:scale(1.08) rotate(-6deg)}', '''.tx-roarbtn:hover{transform:scale(1.08) rotate(-6deg)}
/* ROAR + BOOM: bílý outline a mírné dýchání (vlastnost scale → nepřebije hover transform) */
.tx-roarbtn{box-shadow:0 0 0 3px #FFD23F,0 0 0 6px #fff,0 0 18px rgba(255,210,63,.45);animation:txBreath 2.8s ease-in-out infinite}
.tx-boom{clip-path:none;background:none;border:0;isolation:isolate;animation:txBreath 3.2s ease-in-out -.8s infinite;
  filter:drop-shadow(2.5px 0 0 #fff) drop-shadow(-2.5px 0 0 #fff) drop-shadow(0 2.5px 0 #fff) drop-shadow(0 -2.5px 0 #fff)}
.tx-boom::before,.tx-boom::after{content:"";position:absolute;z-index:-1;clip-path:polygon(50% 0,61% 22%,85% 8%,78% 34%,100% 42%,80% 58%,94% 84%,66% 74%,54% 100%,42% 76%,14% 92%,22% 62%,0 50%,22% 38%,10% 12%,38% 22%)}
.tx-boom::before{inset:0;background:#1E2A44}
.tx-boom::after{inset:4px;background:#9BE15D}
@keyframes txBreath{0%,100%{scale:1}50%{scale:1.06}}
@media(prefers-reduced-motion:reduce){.tx-roarbtn,.tx-boom{animation:none}}''', 'trex')
wr('trex.html', t)

# ---------- kosik.js ----------
k = rd('assets/js/kosik.js')
k = sub(k, "    + '@media (prefers-reduced-motion:reduce){.kk-fab,.kk-panel,.kk-it,.kk-add,.kk-mini,.kk-go{transition:none;animation:none}}';",
"""    /* bily outline na vsech „Pridat do poptavky“ */
    + '.kk-add,.kk-prod{box-shadow:0 0 0 2px rgba(255,255,255,.88),0 10px 22px rgba(74,46,134,.34)}'
    + '.kk-add:hover,.kk-prod:hover{box-shadow:0 0 0 2px #fff,0 16px 30px rgba(74,46,134,.45)}'
    /* sekce Poptavka: sekundarni tlacitko vedle hlavniho, odsazene a odlisene (mensi svetlejsi pilulka) */
    + '.page-cta .kk-add{vertical-align:middle;margin:0 28px 0 0;min-height:54px;padding:0 26px;border-radius:60px;font-size:1rem;'
    + 'background:linear-gradient(140deg,#8C6FD0,#5C40A0);box-shadow:0 0 0 2.5px #fff,0 10px 22px rgba(74,46,134,.3)}'
    + '.page-cta .kk-add:hover{box-shadow:0 0 0 2.5px #fff,0 16px 30px rgba(74,46,134,.42)}'
    + '.page-cta .kk-add+.btn{vertical-align:middle}'
    + '@media (max-width:620px){.page-cta .kk-add{display:flex;margin:0 auto 22px}}'
    + '@media (prefers-reduced-motion:reduce){.kk-fab,.kk-panel,.kk-it,.kk-add,.kk-mini,.kk-go{transition:none;animation:none}}';""", 'kosik')
wr('assets/js/kosik.js', k)

# ---------- waves.css: glow se neořezává na hranách svého boxu (ořízne ho až maska vlny) ----------
w = rd('assets/css/waves.css')
w = sub(w, '.wv-glow{position:absolute;inset:0;overflow:hidden;pointer-events:none}', '.wv-glow{position:absolute;inset:0;overflow:visible;pointer-events:none}', 'waves')
wr('assets/css/waves.css', w)

# ---------- index.html: oranžová vlna jako vlny v pozadí, 3D okraj, teplé světlo místo bílého ----------
x = rd('index.html')
x = sub(x, "  #sluzby .sv-bg .wv-glow i:nth-child(2){background:radial-gradient(circle,rgba(255,255,255,.95) 0%,rgba(255,250,232,.6) 36%,rgba(255,250,232,0) 68%)}",
"""  #sluzby .sv-bg .wv-glow i:nth-child(2){background:radial-gradient(circle,rgba(255,255,255,.95) 0%,rgba(255,250,232,.6) 36%,rgba(255,250,232,0) 68%)}
  /* 2026-12-11: vlna „vepředu“ – horní lem světla + spodní stín sledují tvar vlny (maska), světlo teplé zlaté místo bílého, výraznější stín */
  #sluzby .sv-drop{filter:drop-shadow(0 24px 22px rgba(120,62,0,.26)) drop-shadow(0 6px 6px rgba(27,30,68,.14))}
  #sluzby .sv-bg::before,#sluzby .sv-bg::after{content:"";position:absolute;left:0;right:0;pointer-events:none}
  #sluzby .sv-bg::before{top:0;height:110px;background:linear-gradient(180deg,rgba(255,246,214,.55),rgba(255,246,214,0))}
  #sluzby .sv-bg::after{bottom:0;height:130px;background:linear-gradient(0deg,rgba(176,92,8,.34),rgba(176,92,8,0))}
  #sluzby .sv-bg .wv-glow i:nth-child(1){background:radial-gradient(circle,rgba(255,228,150,.7) 0%,rgba(255,214,110,.35) 40%,rgba(255,214,110,0) 68%)}
  #sluzby .sv-bg .wv-glow i:nth-child(2){background:radial-gradient(circle,rgba(214,120,16,.32) 0%,rgba(214,120,16,.14) 40%,rgba(214,120,16,0) 68%)}""", 'index')
x = x.replace('waves.css?v=20261026c', 'waves.css?v=20261211b')
wr('index.html', x)

# ---------- fx.js: kurzor (jednoduchý), lightbox, okraje karuselů ----------
j = rd('assets/js/fx.js')
a = j.index('  /* ---------- kurzor = balónkové kuličky')
b = j.index('  /* ---------- služby: pinovaná scéna')
NEW = r'''  /* ---------- sdílené styly: kurzor, lightbox, měkký levý okraj karuselů ---------- */
  function css() {
    var s = document.createElement("style");
    s.textContent =
      "html.am-nocur,html.am-nocur *{cursor:none!important}html.am-nocur input:not([type=checkbox]):not([type=radio]):not([type=range]),html.am-nocur textarea,html.am-nocur select,html.am-nocur iframe{cursor:auto!important}" +
      ".am-cur{position:fixed;left:0;top:0;z-index:2147483600;pointer-events:none;opacity:0;transition:opacity .2s;will-change:transform}" +
      ".am-cur i{position:absolute;border-radius:50%;transition:transform .2s cubic-bezier(.3,1.5,.5,1),opacity .2s}" +
      ".am-cur .d{width:12px;height:12px;margin:-6px 0 0 -6px;background:#FFD23F;box-shadow:0 0 0 2px #1E2A44}" +
      ".am-cur .r{width:36px;height:36px;margin:-18px 0 0 -18px;border:2px solid #1E2A44;opacity:0;transform:scale(.4)}" +
      ".am-cur.hot .r{opacity:.8;transform:scale(1)}.am-cur.hot .d{transform:scale(.75)}.am-cur.dn .d{transform:scale(.5)}" +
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

  /* ---------- kurzor: žlutá tečka s navy lemem místo šipky, nad odkazy kolem ní kroužek. Pozice se zapisuje hned v pointermove. ---------- */
  function trail() {
    if (RM || !FINE) return;
    var c = document.createElement("div"); c.className = "am-cur"; c.setAttribute("aria-hidden", "true");
    c.innerHTML = '<i class="r"></i><i class="d"></i>'; document.body.appendChild(c);
    var on = false, HOT = "a,button,[data-pm],[role=button],label,summary,.tile,.best,.di-card";
    function show(v) { if (on === v) return; on = v; c.style.opacity = v ? "1" : "0"; document.documentElement.classList.toggle("am-nocur", v); }
    addEventListener("pointermove", function (e) {
      if (e.pointerType && e.pointerType !== "mouse") { show(false); return; }
      c.style.transform = "translate3d(" + e.clientX + "px," + e.clientY + "px,0)"; show(true);
      c.classList.toggle("hot", !!(e.target.closest && e.target.closest(HOT)));
    }, { passive: true });
    document.addEventListener("mouseout", function (e) { if (!e.relatedTarget) show(false); });
    addEventListener("blur", function () { show(false); });
    addEventListener("pointerdown", function () { c.classList.add("dn"); }, { passive: true });
    addEventListener("pointerup", function () { c.classList.remove("dn"); }, { passive: true });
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

'''
j = j[:a] + NEW + j[b:]
j = sub(j, 'function boot() { trail(); dino(start); }', 'function boot() { css(); trail(); lightbox(); dino(start); }', 'fx')
wr('assets/js/fx.js', j)

# ---------- verze na všech stránkách ----------
for p in glob.glob(os.path.join(R, '*.html')):
    s = io.open(p, encoding='utf8', newline='').read(); o = s
    s = s.replace('fx.js?v=20261211a', 'fx.js?v=20261211b').replace('kosik.js?v=20261125b', 'kosik.js?v=20261211b').replace('waves.css?v=20261026c', 'waves.css?v=20261211b')
    if s != o: io.open(p, 'w', encoding='utf8', newline='').write(s)
print('ok')
