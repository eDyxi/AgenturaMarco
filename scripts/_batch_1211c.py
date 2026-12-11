# Dávka 2026-12-11 c (1/2): písmo Nunito latin (diakritika), měkčí bílé podnadpisy, dino tvar + tlama, hloubka fialových vln,
# barevné pilulky balíčků + výraznější texty karet, Hry: balíček stolních her s výběrem 4 her ve 3D kartě.
import io, os, re, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(p): return io.open(os.path.join(R, p), encoding='utf8', newline='').read()
def wr(p, s): io.open(os.path.join(R, p), 'w', encoding='utf8', newline='').write(s)
def sub(s, old, new, p=''):
    crlf = '\r\n' in s
    if crlf: old, new = old.replace('\n', '\r\n'), new.replace('\n', '\r\n')
    n = s.count(old); assert n == 1, (p, n, old[:90]); return s.replace(old, new)
HTML = sorted(glob.glob(os.path.join(R, '*.html')))

# ---------- A) finale.css: chybějící Nunito latin (základní písmena padala na Arial, diakritika byla v Nunitu) ----------
f = rd('assets/css/finale.css')
assert 'nunito-latin.woff2' not in f
lines = f.split('\n'); i = next(k for k, l in enumerate(lines) if 'nunito-latin-ext.woff2' in l)
eol = '\r' if lines[i].endswith('\r') else ''
lines.insert(i + 1, "@font-face { font-family: 'Nunito'; font-style: normal; font-weight: 400 800; font-display: swap; src: url(/assets/fonts/nunito-latin.woff2) format('woff2'); unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; }" + eol)
wr('assets/css/finale.css', '\n'.join(lines))

# ---------- B) bílé podnadpisy: ostrý černý obrys → měkký fialový stín (čitelnější, ve stylu stránky) ----------
SOFT = '-webkit-text-stroke:0;text-shadow:0 1px 0 rgba(43,28,96,.75),0 0 3px rgba(43,28,96,.8),0 2px 14px rgba(43,28,96,.42)'
rx = re.compile(r'-webkit-text-stroke:(?:1\.8|\.75)px #000;paint-order:stroke fill;\s*text-shadow:none')
tot = 0
for p in HTML:
    s = io.open(p, encoding='utf8', newline='').read(); s2, n = rx.subn(SOFT, s); tot += n
    if n: io.open(p, 'w', encoding='utf8', newline='').write(s2)
print('podnadpisy:', tot)

# ---------- C) dino: hranatější lebka T-Rexe, bez bílé lajny, tlama otevřená málo s tmavou dutinou ----------
x = rd('index.html')
SK_OLD = 'M330 250C350 214 352 160 334 126C318 98 280 86 248 92C236 94 226 100 218 108C190 118 140 128 108 140C84 150 72 168 74 188C76 204 84 214 98 216C150 220 210 228 262 240C284 246 306 252 330 250Z'
SK_NEW = 'M334 252C346 222 350 178 343 146L328 118C308 106 284 102 264 102C254 93 240 92 229 100C200 112 150 124 112 134C92 139 80 147 78 160L76 196C78 208 86 216 100 218C150 222 210 230 262 240C286 246 310 252 334 252Z'
assert x.count(SK_OLD) == 2; x = x.replace(SK_OLD, SK_NEW)
x = sub(x, '<path d="M128 136C178 116 240 96 300 104" stroke="#fff" stroke-width="10" opacity=".13"/>', '', 'dino')
x = sub(x, '<path d="M74 196C76 208 84 216 98 218C150 222 210 230 262 242L260 232C210 222 150 214 102 208C88 206 78 202 74 196Z"',
        '<path d="M76 196C78 208 86 216 100 218C150 222 210 230 262 242L260 232C210 222 150 214 104 208C90 206 80 202 76 196Z"', 'dino')
x = sub(x, '<ellipse cx="94" cy="160" rx="8" ry="4.5" transform="rotate(-32 94 160)"', '<ellipse cx="94" cy="150" rx="8" ry="4.5" transform="rotate(-20 94 150)"', 'dino')
x = sub(x, '<linearGradient id="dnO" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EE9462"/><stop offset="1" stop-color="#A63F2A"/></linearGradient>',
        '<linearGradient id="dnO" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7A2222"/><stop offset="1" stop-color="#2E0A0A"/></linearGradient>', 'dino')
m = re.findall(r'<g class="dn-m2">.*?</g>', x, re.S); assert len(m) == 1
teethL = ''.join(f'M{a} {b}l4-10 4 9Z' for a, b in [(116,258),(134,268),(152,274),(170,277),(188,278),(206,277),(224,275),(242,271),(260,265),(278,258)])
x = x.replace(m[0], f'''<g class="dn-m2">
      <path d="M100 218C150 222 210 230 262 242L306 256C276 276 220 284 160 278C130 274 110 262 102 246Z" fill="url(#dnO)"/>
      <path d="M150 272C176 262 232 262 270 268C240 282 186 284 150 272Z" fill="#B34A55" stroke="none"/>
      <path d="M102 246C104 268 118 284 146 290C204 300 266 290 296 272C314 262 326 256 334 252L306 256C276 276 220 284 160 278C130 274 110 262 102 246Z" fill="url(#dnG)"/>
      <path d="M102 246C110 262 130 274 160 278C220 284 276 276 306 256" stroke="#E58A55" stroke-width="5"/>
      <path d="{teethL}" fill="#F3EAD2" stroke-width="1.8"/>
    </g>''')
wr('index.html', x)

# ---------- D) fialové vlny v popředí: jemný světelný lem nahoře + stín dole (jako oranžová na indexu, slaběji) ----------
w = rd('assets/css/waves.css')
w = w.rstrip('\n') + '''
/* 2026-12-11: hloubka fialových vln (lem světla nahoře, stín dole sledují tvar vlny přes masku); jemně, ať to nebije do očí */
.ws-bg::before,.ws-bg::after,.baleni.wv::before,.baleni.wv::after{content:"";position:absolute;left:0;right:0;pointer-events:none;z-index:0}
.ws-bg::before,.baleni.wv::before{top:0;height:96px;background:linear-gradient(180deg,rgba(225,210,255,.22),rgba(225,210,255,0))}
.ws-bg::after,.baleni.wv::after{bottom:0;height:120px;background:linear-gradient(0deg,rgba(22,12,58,.32),rgba(22,12,58,0))}
.baleni.wv{position:relative}
.ws-drop.wv-drop{filter:drop-shadow(0 20px 18px rgba(38,22,92,.22)) drop-shadow(0 5px 5px rgba(27,30,68,.12))}
'''
wr('assets/css/waves.css', w)

# ---------- E) balíčky: barevné pilulky podle balíčku + výraznější texty karet ----------
TAGS = {'V BALÍČKU': 'pt-start', 'ZE STARTU': 'pt-start', 'Z PLUS': 'pt-plus', 'NAVÍC V PLUS': 'pt-plus', 'NAVÍC V MAX': 'pt-max'}
PCSS = '''<style>
/* 2026-12-11: pilulky podle balíčku (START oranžová, PLUS fialová, MAX zlatá), bílý lem, dýchání; výraznější text karty */
.ptile-tag.pt-start,.ptile-tag.pt-plus,.ptile-tag.pt-max{font-size:.72rem;letter-spacing:.1em;padding:8px 13px 7px;border-radius:999px;color:#fff;
  box-shadow:0 0 0 2px #fff,0 6px 16px rgba(14,9,36,.45);text-shadow:0 1px 2px rgba(0,0,0,.35);animation:ptBreath 2.6s ease-in-out infinite}
.ptile-tag.pt-start{background:linear-gradient(140deg,#FFB547,#E2760F 60%,#B44708)}
.ptile-tag.pt-plus{background:linear-gradient(140deg,#C9B8F5,#7E5FC7 55%,#4E3291)}
.ptile-tag.pt-max{background:linear-gradient(140deg,#FFF0A8,#F2C23A 45%,#B98208);color:#3A2600;text-shadow:0 1px 0 rgba(255,255,255,.45)}
.ptile-tag.pt-start::before,.ptile-tag.pt-plus::before,.ptile-tag.pt-max::before{content:"★";margin-right:6px}
.ptile-tag.pt-start::after,.ptile-tag.pt-plus::after,.ptile-tag.pt-max::after{content:"";position:absolute;inset:-5px;border-radius:inherit;pointer-events:none;
  box-shadow:0 0 16px 2px rgba(255,255,255,.75);opacity:0;animation:ptGlow 2.6s ease-in-out infinite}
@keyframes ptBreath{0%,100%{scale:1}50%{scale:1.07}}
@keyframes ptGlow{0%,100%{opacity:0}50%{opacity:.9}}
.ptile h3{font-size:1.22rem;letter-spacing:.005em}
.ptile p{font-size:.94rem;font-weight:700;line-height:1.5}
.ptile-more{align-self:flex-start;display:inline-flex;align-items:center;gap:6px;padding:8px 14px;border-radius:999px;color:#fff!important;
  background:rgba(255,255,255,.16);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.7);transition:transform .2s ease}
.ptile:hover .ptile-more{transform:translateX(4px)}
@media(prefers-reduced-motion:reduce){.ptile-tag.pt-start,.ptile-tag.pt-plus,.ptile-tag.pt-max,.ptile-tag::after{animation:none}.ptile-more{transition:none}}
</style>
</head>'''
for p in ['balicek-start.html', 'balicek-plus.html', 'balicek-max.html']:
    s = rd(p); n0 = 0
    for t, c in TAGS.items():
        o = f'class="ptile-tag">{t}<'; k = s.count(o); n0 += k; s = s.replace(o, f'class="ptile-tag {c}">{t}<')
    assert n0 >= 4, (p, n0)
    s = sub(s, '</head>', PCSS, p); wr(p, s); print(p, 'pilulek', n0)

# ---------- F) Hry: balíček stolních her = 3D karta s výběrem 4 her ----------
h = rd('hry.html')
h = sub(h, '<h3 class="pg-head">Stolní hry do altánu<span>Vyberte 4 z 8 · 9 000 Kč vč. obsluhy</span></h3>',
        '<h3 class="pg-head">Stolní hry do altánu<span class="pg-note">Každou hru si můžete objednat i samostatně. <b>Výhodnější je balíček 4 her za 9 000 Kč</b> včetně altánu a obsluhy.</span></h3>', 'hry')
h = sub(h, '</head>', '''<style>
.pg-head .pg-note{display:block;max-width:640px;margin:12px auto 0;font:700 1.02rem/1.55 'Nunito',sans-serif;-webkit-text-stroke:0;color:#fff;
  text-shadow:0 1px 0 rgba(43,28,96,.75),0 0 3px rgba(43,28,96,.8),0 2px 14px rgba(43,28,96,.42)}
.pg-head .pg-note b{color:#FFD23F;font-weight:800}
/* výběr her: 3D karta */
.hp{position:fixed;inset:0;z-index:12000;display:grid;place-items:center;padding:20px;background:rgba(14,9,36,.72);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);
  opacity:0;visibility:hidden;transition:opacity .25s ease,visibility 0s linear .25s}
.hp.on{opacity:1;visibility:visible;transition:opacity .25s ease}
.hp-stage{perspective:1200px;width:min(860px,100%)}
.hp-card{position:relative;border-radius:30px;padding:30px 30px 26px;color:#fff;transform-style:preserve-3d;transform:translateY(16px) scale(.96);opacity:0;
  transition:transform .4s cubic-bezier(.2,1.3,.4,1),opacity .3s ease;max-height:calc(100vh - 40px);overflow:auto;
  background:radial-gradient(120% 80% at 0% 0%,rgba(255,210,63,.18),transparent 55%),linear-gradient(155deg,#5B3FA6 0%,#3A2672 60%,#251852 100%);
  box-shadow:0 0 0 2px rgba(255,210,63,.85),0 0 0 6px rgba(255,255,255,.18),0 0 40px rgba(255,210,63,.35),0 30px 80px rgba(8,6,30,.6)}
.hp.on .hp-card{transform:none;opacity:1}
.hp-glare{position:absolute;inset:0;border-radius:inherit;pointer-events:none;overflow:hidden}
.hp-glare i{position:absolute;width:60%;aspect-ratio:1;left:20%;top:-20%;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.22),transparent 65%);will-change:transform}
.hp-x{position:absolute;top:14px;right:14px;width:44px;height:44px;border:0;border-radius:50%;cursor:pointer;background:#FFD23F;color:#1E2A44;font:900 1.6rem/1 'Baloo 2';box-shadow:0 0 0 3px #fff}
.hp-badge{display:inline-block;font:900 .72rem/1 'Baloo 2';letter-spacing:.14em;padding:8px 14px;border-radius:99px;background:#FFD23F;color:#1E2A44;box-shadow:0 0 0 2px #fff}
.hp h3{margin:12px 0 4px;font:900 clamp(1.5rem,3vw,2rem)/1.1 'Baloo 2';text-shadow:0 0 16px rgba(255,210,63,.5)}
.hp-lead{margin:0;font-weight:700;color:rgba(255,255,255,.88)}
.hp-row{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;margin:16px 0 14px}
.hp-price{font:900 1.6rem/1 'Baloo 2';color:#FFD23F}.hp-price span{font-size:.9rem;color:rgba(255,255,255,.8);margin-left:6px}
.hp-count{font:900 1rem/1 'Baloo 2';padding:9px 16px;border-radius:99px;background:rgba(255,255,255,.14);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.6)}
.hp-count.full{background:#43C463;color:#0E2A16;box-shadow:0 0 0 2px #fff}
.hp-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.hp-g{position:relative;border:0;padding:0;cursor:pointer;border-radius:18px;overflow:hidden;background:#fff;text-align:left;
  box-shadow:0 0 0 2px rgba(255,255,255,.35),0 8px 18px rgba(8,6,30,.35);transition:transform .2s cubic-bezier(.3,1.5,.5,1),opacity .2s}
.hp-g img{display:block;width:100%;aspect-ratio:1;object-fit:cover}
.hp-g b{display:block;padding:8px 10px 9px;font:800 .9rem/1.15 'Baloo 2';color:#2B1E52;background:#fff}
.hp-g::after{content:"✓";position:absolute;top:8px;right:8px;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;
  font:900 1rem/1 'Baloo 2';background:#43C463;color:#fff;box-shadow:0 0 0 2px #fff;opacity:0;transform:scale(.4);transition:transform .25s cubic-bezier(.3,1.6,.5,1),opacity .2s}
.hp-g:hover{transform:translateY(-4px)}
.hp-g.sel{box-shadow:0 0 0 4px #FFD23F,0 0 22px rgba(255,210,63,.55)}
.hp-g.sel::after{opacity:1;transform:none}
.hp-grid.full .hp-g:not(.sel){opacity:.45}
.hp-g:focus-visible,.hp-x:focus-visible,.hp-go:focus-visible{outline:3px solid #38B6FF;outline-offset:3px}
.hp-go{display:block;width:100%;margin-top:18px;border:0;cursor:pointer;border-radius:60px;padding:16px 22px;font:900 1.1rem/1 'Baloo 2';color:#1E2A44;
  background:linear-gradient(180deg,#FFE27A,#F2B52C);box-shadow:0 0 0 2.5px #fff,0 12px 26px rgba(242,181,44,.4);transition:transform .2s ease,opacity .2s}
.hp-go:hover{transform:translateY(-2px)}.hp-go[disabled]{opacity:.45;cursor:not-allowed;transform:none}
.hp-note{margin:10px 0 0;text-align:center;font-size:.86rem;font-weight:700;color:rgba(255,255,255,.75)}
@media(max-width:700px){.hp-card{padding:24px 16px 20px}.hp-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(prefers-reduced-motion:reduce){.hp,.hp-card,.hp-g,.hp-g::after,.hp-go{transition:none}}
</style>
</head>''', 'hry')
h = sub(h, '</body>', '''<script>
/* Hry: balíček stolních her – klik na kartu „Stolní hry v altánu“ (i na její tlačítko) otevře 3D kartu, kde se vybírají 4 hry z 8 */
(function(){
  var card=document.querySelector('.fcard[data-kk-item="hry-stolni"]'); if(!card) return;
  var RM=matchMedia('(prefers-reduced-motion: reduce)').matches, FINE=matchMedia('(hover:hover) and (pointer:fine)').matches;
  var games=[].map.call(document.querySelectorAll('.pgrid--4 .fcard'),function(c){return {id:c.getAttribute('data-kk-item'),name:c.getAttribute('data-kk-name'),img:c.getAttribute('data-kk-img')};});
  var esc=function(t){return String(t).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});};
  var hp=document.createElement('div'); hp.className='hp'; hp.setAttribute('role','dialog'); hp.setAttribute('aria-modal','true'); hp.setAttribute('aria-labelledby','hpT'); hp.setAttribute('data-lenis-prevent','');
  hp.innerHTML='<div class="hp-stage"><div class="hp-card"><div class="hp-glare"><i></i></div><button class="hp-x" type="button" aria-label="Zavřít">×</button>'+
    '<span class="hp-badge">BALÍČEK</span><h3 id="hpT">Stolní hry v altánu</h3><p class="hp-lead">Vyberte 4 hry z 8. Altán 6×3 m postavíme, hry připravíme a celou dobu je obsluhujeme.</p>'+
    '<div class="hp-row"><div class="hp-price">9 000 Kč<span>vč. altánu a obsluhy</span></div><div class="hp-count" aria-live="polite">0 / 4 vybráno</div></div>'+
    '<div class="hp-grid">'+games.map(function(g){return '<button class="hp-g" type="button" aria-pressed="false" data-id="'+esc(g.id)+'"><img src="'+esc(g.img)+'" alt="" loading="lazy" decoding="async"><b>'+esc(g.name)+'</b></button>';}).join('')+'</div>'+
    '<button class="hp-go" type="button" disabled>Vyberte ještě 4 hry</button><p class="hp-note">Jednotlivé hry jdou objednat i samostatně níž na stránce.</p></div></div>';
  document.body.appendChild(hp);
  var c=hp.querySelector('.hp-card'), grid=hp.querySelector('.hp-grid'), cnt=hp.querySelector('.hp-count'), go=hp.querySelector('.hp-go'), gl=hp.querySelector('.hp-glare i'), last=null;
  function sel(){return [].slice.call(grid.querySelectorAll('.hp-g.sel'));}
  function upd(){var n=sel().length; cnt.textContent=n+' / 4 vybráno'; cnt.classList.toggle('full',n===4); grid.classList.toggle('full',n===4);
    go.disabled=n!==4; go.textContent=n===4?'＋ Přidat balíček do poptávky':'Vyberte ještě '+(4-n)+(4-n===1?' hru':' hry');}
  grid.addEventListener('click',function(e){var b=e.target.closest('.hp-g'); if(!b) return; var on=b.classList.contains('sel');
    if(!on&&sel().length>=4) return; b.classList.toggle('sel',!on); b.setAttribute('aria-pressed',!on?'true':'false'); upd();});
  function open(){last=document.activeElement; hp.classList.add('on'); document.body.style.overflow='hidden'; upd(); hp.querySelector('.hp-x').focus({preventScroll:true});}
  function close(){hp.classList.remove('on'); document.body.style.overflow=''; c.style.transform=''; if(last&&last.focus) last.focus({preventScroll:true});}
  hp.querySelector('.hp-x').addEventListener('click',close);
  hp.addEventListener('click',function(e){if(e.target===hp||e.target.classList.contains('hp-stage')) close();});
  addEventListener('keydown',function(e){if(e.key==='Escape'&&hp.classList.contains('on')) close();});
  go.addEventListener('click',function(){
    var names=sel().map(function(b){return b.querySelector('b').textContent;}); if(names.length!==4||!window.AMCart) return;
    AMCart.remove('hry-stolni'); AMCart.add('hry-stolni',{name:'Stolní hry v altánu: '+names.join(', '),img:card.getAttribute('data-kk-img'),price:'9 000 Kč'});
    close(); if(AMCart.open) AMCart.open();
  });
  /* klik na kartu nebo její tlačítko → výběr (capture: dřív než detail karty a přímé přidání) */
  document.addEventListener('click',function(e){ if(!card.contains(e.target)) return; e.preventDefault(); e.stopPropagation(); open(); },true);
  card.addEventListener('keydown',function(e){ if(e.key==='Enter'||e.key===' '){ e.preventDefault(); e.stopPropagation(); open(); } },true);
  /* jemný 3D náklon za kurzorem */
  if(FINE&&!RM){ var tx=0,ty=0,cx=0,cy=0,raf=0;
    function step(){cx+=(tx-cx)*.14; cy+=(ty-cy)*.14; c.style.transform='rotateX('+cy.toFixed(2)+'deg) rotateY('+cx.toFixed(2)+'deg)'; gl.style.transform='translate('+(cx*14)+'px,'+(-cy*14)+'px)';
      raf=(Math.abs(tx-cx)>.02||Math.abs(ty-cy)>.02)?requestAnimationFrame(step):0;}
    hp.addEventListener('pointermove',function(e){ if(!hp.classList.contains('on')) return; var r=c.getBoundingClientRect();
      tx=((e.clientX-r.left)/r.width-.5)*7; ty=-((e.clientY-r.top)/r.height-.5)*6; if(!raf) raf=requestAnimationFrame(step);});
    hp.addEventListener('pointerleave',function(){tx=ty=0; if(!raf) raf=requestAnimationFrame(step);}); }
})();
</script>
</body>''', 'hry')
wr('hry.html', h)

for p in HTML:
    s = io.open(p, encoding='utf8', newline='').read(); o = s
    s = s.replace('finale.css?v=20261024a', 'finale.css?v=20261211c').replace('waves.css?v=20261211b', 'waves.css?v=20261211c')
    if s != o: io.open(p, 'w', encoding='utf8', newline='').write(s)
print('ok')
