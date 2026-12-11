# Dávka: nový T-Rex v intru (podle fotky kostýmu), karta v intru drží při hoveru, kurzor = kuličky (bez nativního kurzoru, bez lagu)
import io, os, re, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def rd(p): return io.open(os.path.join(R, p), encoding='utf8', newline='').read()
def wr(p, s): io.open(os.path.join(R, p), 'w', encoding='utf8', newline='').write(s)
def sub(s, old, new, p=''):
    n = s.count(old); assert n == 1, (p, n, old[:70]); return s.replace(old, new)

# ---------------- 1) SVG hlavy + ruky ----------------
teethU = ''.join(f'M{x} {y}l4 11 4-10Z' for x, y in [(92,231),(108,232),(124,233),(140,234),(156,235),(172,236),(188,237),(204,239),(220,241),(236,243)])
teethL = ''.join(f'M{x} {y}l4-11 4 10Z' for x, y in [(110,289),(126,297),(144,301),(162,303),(180,303),(198,302),(216,299),(234,294),(252,287)])
SKULL = 'M322 246C340 214 346 172 330 140C314 112 276 100 246 108C232 112 222 120 212 130C180 142 128 156 92 172C66 184 52 200 56 214C58 224 70 230 84 230C140 232 200 236 254 244C270 246 290 250 322 246Z'
HEAD = f'''<svg class="dn-hs" viewBox="0 0 420 400" fill="none" stroke="#2A1210" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" focusable="false">
  <defs>
    <linearGradient id="dnG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B95C5E"/><stop offset=".5" stop-color="#924043"/><stop offset="1" stop-color="#62252B"/></linearGradient>
    <linearGradient id="dnD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8C383C"/><stop offset="1" stop-color="#4C1B20"/></linearGradient>
    <linearGradient id="dnM" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F4A672"/><stop offset="1" stop-color="#D8673C"/></linearGradient>
    <linearGradient id="dnO" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EE9462"/><stop offset="1" stop-color="#A63F2A"/></linearGradient>
    <linearGradient id="dnK" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5A463E"/><stop offset="1" stop-color="#140B08"/></linearGradient>
    <radialGradient id="dnE" cx=".38" cy=".35" r=".75"><stop offset=".15" stop-color="#FFD866"/><stop offset=".65" stop-color="#E39A1A"/><stop offset="1" stop-color="#7A4A08"/></radialGradient>
    <pattern id="dnSc" width="14" height="12" patternUnits="userSpaceOnUse"><path d="M0 12c2-6 5-8 7-8s5 2 7 8M-7 6c2-6 5-8 7-8s5 2 7 8M7 6c2-6 5-8 7-8s5 2 7 8" fill="none" stroke="#3A1210" stroke-width="1.1" opacity=".5"/></pattern>
  </defs>
    <path d="M175 400C178 350 186 300 200 262L318 236C330 290 326 350 318 400Z" fill="url(#dnD)"/>
    <path d="M200 266C192 304 186 352 184 400H232C230 352 234 304 246 262Z" fill="#C0716A" opacity=".45" stroke="none"/>
    <path d="M302 262c-14 10-18 26-14 40M313 300c-14 8-20 22-16 38" stroke="#3E1418" stroke-width="7" opacity=".45"/>
    <g class="dn-m2">
      <path d="M86 232C140 236 200 240 258 246L302 256C262 292 200 306 140 302C112 298 96 282 90 260Z" fill="url(#dnO)"/>
      <path d="M128 290C160 272 222 270 264 284C232 302 170 306 128 290Z" fill="#C24E58" stroke="none"/>
      <path d="M92 262C96 290 110 310 136 316C190 326 250 312 282 288C300 274 314 262 322 246L302 256C262 292 200 306 140 302C114 298 98 284 92 262Z" fill="url(#dnG)"/>
      <path d="M92 262C98 284 114 298 140 302C200 306 262 292 302 256" stroke="#E58A55" stroke-width="5"/>
      <path d="{teethL}" fill="#F3EAD2" stroke-width="1.8"/>
    </g>
    <g class="dn-m1">
      <path d="M84 232C80 240 86 250 100 254C150 264 210 272 262 270C290 268 312 258 322 246L254 244C200 236 140 232 84 232Z" fill="url(#dnG)"/>
      <path d="M90 236C140 238 200 242 256 250" stroke="#E58A55" stroke-width="5"/>
    </g>
    <path d="{SKULL}" fill="url(#dnG)"/>
    <path d="{SKULL}" fill="url(#dnSc)" stroke="none" opacity=".55"/>
    <path d="M300 140c-6 14-6 30 0 44M318 150c-6 14-6 28 0 40M280 196c-4 10-4 22 0 32" stroke="#3E1418" stroke-width="6" opacity=".45"/>
    <path d="M140 156C180 136 236 116 292 120" stroke="#fff" stroke-width="10" opacity=".13"/>
    <path d="M60 214C62 226 72 232 86 232C140 234 200 238 254 246L252 236C200 228 140 222 92 220C78 220 66 218 60 214Z" fill="url(#dnM)" stroke-width="2.5"/>
    <path d="{teethU}" fill="#F3EAD2" stroke-width="1.8"/>
    <ellipse cx="74" cy="193" rx="7" ry="4" transform="rotate(-24 74 193)" fill="#2A0C0C" stroke="none"/>
    <g class="dn-cheek" fill="#FF8A6B" opacity="0" stroke="none"><ellipse cx="292" cy="226" rx="16" ry="9"/><ellipse cx="150" cy="208" rx="12" ry="7"/></g>
    <ellipse cx="258" cy="168" rx="28" ry="24" fill="#3E1418" opacity=".5" stroke="none"/>
    <g class="dn-eye"><ellipse cx="180" cy="146" rx="14" ry="14" fill="url(#dnE)" stroke-width="3.5"/><g class="dn-pupil" stroke="none"><ellipse cx="182" cy="147" rx="3" ry="10" fill="#1A0807"/><circle cx="177" cy="142" r="2.4" fill="#fff" opacity=".8"/></g><ellipse class="dn-lid l" cx="180" cy="146" rx="16" ry="16" fill="url(#dnG)"/></g>
    <g class="dn-eye"><ellipse cx="258" cy="170" rx="20" ry="18" fill="url(#dnE)" stroke-width="3.5"/><g class="dn-pupil" stroke="none"><ellipse cx="261" cy="171" rx="4" ry="14" fill="#1A0807"/><circle cx="253" cy="164" r="3.4" fill="#fff" opacity=".8"/></g><ellipse class="dn-lid r" cx="258" cy="170" rx="22" ry="20" fill="url(#dnG)"/></g>
    <path class="dn-brow l" d="M163 130c10-8 26-9 36-2" stroke="#3A1214" stroke-width="7"/>
    <path class="dn-brow r" d="M228 148c14-12 42-14 62-2" stroke="#3A1214" stroke-width="9"/>
    <path d="M180 322C220 334 280 330 324 316L326 344C282 360 220 362 178 350Z" fill="#6B4A2B" stroke-width="3.5"/>
    <path d="M182 330C222 342 280 338 324 324" stroke="#8C6640" stroke-width="2.5"/>
    <g fill="#D9B45A" stroke-width="2"><circle cx="198" cy="339" r="4.5"/><circle cx="224" cy="345" r="4.5"/><circle cx="252" cy="346" r="4.5"/><circle cx="280" cy="342" r="4.5"/><circle cx="305" cy="335" r="4.5"/></g>
    <g><path d="M244 348a8 8 0 1 1 0 16a8 8 0 1 1 0-16ZM240 372a6 10 0 1 1 0 .1ZM232 392a10 5 0 1 1 0 .1Z" stroke="#2A1210" stroke-width="7"/><path d="M244 348a8 8 0 1 1 0 16a8 8 0 1 1 0-16ZM240 372a6 10 0 1 1 0 .1ZM232 392a10 5 0 1 1 0 .1Z" stroke="#B9C1C9" stroke-width="3.5"/></g>
</svg>'''
ARM = '''<svg class="dn-as" viewBox="0 0 420 400" fill="none" stroke="#2A1210" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" focusable="false">
    <path d="M300 400C304 352 316 300 334 262L378 272C368 312 360 356 362 400Z" fill="url(#dnG)"/>
    <path d="M330 320c12 6 26 6 36 0M326 356c12 6 26 6 38 0" stroke="#3E1418" stroke-width="5" opacity=".4"/>
    <path d="M326 262C318 238 330 214 352 210C376 206 392 224 388 248C384 268 366 280 348 278C336 276 328 270 326 262Z" fill="url(#dnG)"/>
    <path d="M340 222C338 200 342 186 350 178L364 182C362 194 360 208 362 222Z" fill="url(#dnG)" stroke-width="3.5"/>
    <path d="M368 226C368 210 372 200 380 194L392 200C388 210 386 222 386 232Z" fill="url(#dnG)" stroke-width="3.5"/>
    <path d="M348 184C346 166 350 150 360 140C364 152 366 168 366 186Z" fill="url(#dnK)" stroke-width="3"/>
    <path d="M378 198C378 184 384 172 394 166C396 178 396 190 392 204Z" fill="url(#dnK)" stroke-width="3"/>
    <path d="M354 176c0-10 2-20 5-28" stroke="#fff" stroke-width="2" opacity=".35"/>
    <path d="M338 268c12 6 28 6 40-2" stroke="#3A1210" stroke-width="3" opacity=".5"/>
    <circle class="dn-tip" cx="360" cy="140" r="2" stroke="none"/>
</svg>'''
s = rd('index.html')
m = re.findall(r'<svg class="dn-hs".*?</svg></div><svg class="dn-as".*?</svg>', s, re.S)
assert len(m) == 1, len(m)
s = s.replace(m[0], HEAD + '</div>' + ARM)
s = sub(s, 'intro.css?v=3', 'intro.css?v=4', 'index')
wr('index.html', s)

# ---------------- 2) intro.css: čelist z pantu, karta drží při hoveru ----------------
c = rd('assets/css/intro.css')
c = sub(c, '.dino-intro .dn-m2{opacity:0;transform:scale(.5)}',
        '.dino-intro .dn-m1,.dino-intro .dn-m2{transform-box:view-box;transform-origin:300px 248px}\n.dino-intro .dn-m2{opacity:0;transform:rotate(-12deg)}', 'css')
c = sub(c, '.dino-intro.smile .dn-m1{opacity:0;transform:scale(.4)}', '.dino-intro.smile .dn-m1{opacity:0;transform:rotate(10deg)}', 'css')
c = sub(c, '.dino-intro.out .di-reveal{', '''/* hover nad kartou: karta zůstane, zvedne se a zesílí záři (scale/translate = samostatné vlastnosti, nepřebijí diPop) */
.dino-intro.hold{animation:none}
.dino-intro .di-card{transition:scale .3s cubic-bezier(.3,1.5,.5,1),translate .3s cubic-bezier(.3,1.5,.5,1)}
.dino-intro.reveal .di-card:hover,.dino-intro.reveal .di-card:focus-visible{scale:1.06;translate:0 -8px}
.dino-intro.reveal .di-card:hover::after{animation-duration:.55s}
.dino-intro.reveal .di-card:hover .di-cgo{background:#FFD23F}
@media(prefers-reduced-motion:reduce){.dino-intro .di-card{transition:none}}
.dino-intro.out .di-reveal{''', 'css')
wr('assets/css/intro.css', c)

# ---------------- 3) fx.js: karta (déle + hold), kurzor ----------------
j = rd('assets/js/fx.js')
j = sub(j, '''      at(1580, function () {                      /* karta ~1,5 s → balónky (už vložené) odhalí stránku */
        phase = 5; cls("out"); at(1500, finish); cleanup(2300);
      });''', '''      /* karta ~2,6 s → balónky odhalí stránku; dokud je nad kartou myš (nebo fokus), čeká – zákazník má čas kliknout */
      var leave = function () { if (phase === 4) at(700, out); };
      function out() {
        if (phase !== 4) return;
        if (card.matches(":hover") || card.matches(":focus-visible")) { cls("hold"); return; }
        phase = 5; card.removeEventListener("pointerleave", leave); card.removeEventListener("blur", leave);
        cls("out"); at(1500, finish); cleanup(2300);
      }
      card.addEventListener("pointerleave", leave); card.addEventListener("blur", leave);
      at(2600, out);''', 'fx')

OLD_TRAIL_START = j.index('  /* ---------- kurzor: „gumové“')
OLD_TRAIL_END = j.index('  /* ---------- služby: pinovaná scéna')
NEW_TRAIL = r'''  /* ---------- kurzor = balónkové kuličky místo systémové šipky. Hlavní kulička sedí přesně na hrotu (pozice se zapíše hned
     v pointermove, bez lerpu), ocásek dobíhá pružinou. Bez SVG goo filtru přes celou obrazovku (ten dělal zpoždění).
     Klik = jiskry. Jen myš (hover:hover + pointer:fine), bez reduced-motion. ---------- */
  function trail() {
    if (RM || !FINE) return;
    var root = document.createElement("div"); root.setAttribute("aria-hidden", "true"); root.className = "am-cur";
    root.style.cssText = "position:fixed;inset:0;z-index:2147483600;pointer-events:none;overflow:hidden;opacity:0;transition:opacity .2s";
    document.body.appendChild(root);
    var css = document.createElement("style");
    css.textContent = "html.am-nocur,html.am-nocur *{cursor:none!important}html.am-nocur input:not([type=checkbox]):not([type=radio]):not([type=range]),html.am-nocur textarea,html.am-nocur select,html.am-nocur iframe{cursor:auto!important}";
    document.head.appendChild(css);
    var cfg = [[22, "#FFD23F"], [16, "#60BEFF"], [12, "#9B7BE0"], [8, "#FF8FB8"]];
    var B = cfg.map(function (c, i) { var d = document.createElement("i");
      d.style.cssText = "position:absolute;left:0;top:0;width:" + c[0] + "px;height:" + c[0] + "px;margin:" + (-c[0] / 2) + "px 0 0 " + (-c[0] / 2) + "px;border-radius:50%;will-change:transform;" +
        "background:radial-gradient(circle at 34% 30%,rgba(255,255,255,.95) 0 12%,transparent 34%)," + c[1] + ";box-shadow:inset -3px -4px 6px rgba(0,0,0,.18)" + (i ? "" : ",0 0 0 2px #1E2A44");
      return { el: d, x: -99, y: -99, s: 1 }; });
    for (var k = B.length - 1; k >= 0; k--) root.appendChild(B[k].el);   /* hlavní kulička nahoře (poslední v DOM) */
    var dot = document.createElement("b");         /* přesný hrot: navy tečka uprostřed hlavní kuličky */
    dot.style.cssText = "position:absolute;left:0;top:0;width:6px;height:6px;margin:-3px 0 0 -3px;border-radius:50%;background:#1E2A44;will-change:transform";
    root.appendChild(dot);
    var cv = document.createElement("canvas"); cv.style.cssText = "position:absolute;inset:0;width:100%;height:100%"; root.insertBefore(cv, root.firstChild);
    var g = cv.getContext("2d"), dpr = 1, W = 0, H = 0, S = [], mx = -99, my = -99, raf = 0, on = false, grow = 0, gT = 0;
    var COL = ["#FFD23F", "#60BEFF", "#9B7BE0", "#43C463", "#FF8FB8"];
    function size() { dpr = Math.min(devicePixelRatio || 1, 2); W = innerWidth; H = innerHeight; cv.width = W * dpr; cv.height = H * dpr; g.setTransform(dpr, 0, 0, dpr, 0, 0); }
    size(); addEventListener("resize", size);
    function kick() { if (!raf) raf = requestAnimationFrame(step); }
    function head() {
      var b = B[0], sc = b.s * (1 + grow * .6);
      b.el.style.transform = "translate3d(" + mx + "px," + my + "px,0) scale(" + sc.toFixed(3) + ")";
      dot.style.transform = "translate3d(" + mx + "px," + my + "px,0)";
    }
    var HOT = "a,button,[data-pm],[role=button],label,summary,.tile,.best,.di-card";
    function show(v) { if (on === v) return; on = v; root.style.opacity = v ? "1" : "0"; document.documentElement.classList.toggle("am-nocur", v); }
    addEventListener("pointermove", function (e) {
      if (e.pointerType && e.pointerType !== "mouse") { show(false); return; }
      mx = e.clientX; my = e.clientY;
      if (!on) { B.forEach(function (b) { b.x = mx; b.y = my; }); show(true); }
      gT = e.target.closest && e.target.closest(HOT) ? 1 : 0;
      head(); kick();
    }, { passive: true });
    document.addEventListener("mouseout", function (e) { if (!e.relatedTarget) show(false); });
    addEventListener("blur", function () { show(false); });
    addEventListener("pointerdown", function (e) {
      if (e.pointerType && e.pointerType !== "mouse") return;
      for (var i = 0; i < 10; i++) S.push({ x: e.clientX, y: e.clientY, a: i / 10 * Math.PI * 2 + .3, t: 0, c: COL[i % COL.length] });
      B[0].s = .72; kick();
    }, { passive: true });
    function step() {
      raf = 0; var moving = false;
      grow += (gT - grow) * .25;
      B[0].x = mx; B[0].y = my; B[0].s += (1 - B[0].s) * .25;
      if (Math.abs(1 - B[0].s) > .01 || Math.abs(gT - grow) > .01) moving = true;
      head();
      for (var i = 1; i < B.length; i++) {
        var b = B[i], p = B[i - 1];
        b.x += (p.x - b.x) * .55; b.y += (p.y - b.y) * .55;
        if (Math.abs(p.x - b.x) > .2 || Math.abs(p.y - b.y) > .2) moving = true;
        b.el.style.transform = "translate3d(" + b.x.toFixed(1) + "px," + b.y.toFixed(1) + "px,0)";
      }
      g.clearRect(0, 0, W, H);
      S = S.filter(function (s) { return (s.t += 1 / 26) < 1; });
      S.forEach(function (s) {
        var e = 1 - Math.pow(1 - s.t, 3), r0 = 8 + e * 26, r1 = r0 + 12 * (1 - s.t);
        g.strokeStyle = s.c; g.globalAlpha = 1 - s.t; g.lineWidth = 3; g.lineCap = "round"; g.beginPath();
        g.moveTo(s.x + Math.cos(s.a) * r0, s.y + Math.sin(s.a) * r0); g.lineTo(s.x + Math.cos(s.a) * r1, s.y + Math.sin(s.a) * r1); g.stroke();
      });
      g.globalAlpha = 1;
      if (moving || S.length) raf = requestAnimationFrame(step);
    }
    document.addEventListener("visibilitychange", function () { if (document.hidden && raf) { cancelAnimationFrame(raf); raf = 0; } });
  }

'''
j = j[:OLD_TRAIL_START] + NEW_TRAIL + j[OLD_TRAIL_END:]
# kurzor běží hned (i během intra), ne až po něm
j = sub(j, 'function start() { smooth(); heads(); trail(); if', 'function start() { smooth(); heads(); if', 'fx')
j = sub(j, '''  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", function () { dino(start); });
  else dino(start);''', '''  function boot() { trail(); dino(start); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();''', 'fx')
j = sub(j, 'gumové kuličky za kurzorem', 'balónkový kurzor', 'fx')
wr('assets/js/fx.js', j)

# ---------------- 4) ?v= fx.js na všech stránkách ----------------
for p in glob.glob(os.path.join(R, '*.html')):
    t = io.open(p, encoding='utf8', newline='').read()
    if 'fx.js?v=20261026d' in t:
        assert t.count('fx.js?v=20261026d') == 1, p
        io.open(p, 'w', encoding='utf8', newline='').write(t.replace('fx.js?v=20261026d', 'fx.js?v=20261211a'))
print('ok')
