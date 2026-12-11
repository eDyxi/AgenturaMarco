# Dávka 2026-12-11 c (doladění): karta fkpack (lem při hoveru, fotka přes celou výšku), kontrast poznámky u stolních her,
# mezera u „Fotky a detail“, dino bez růžové tváře, ROAR v rohu karty (nepřekrývá tlamu)
import io, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(p): return io.open(os.path.join(R, p), encoding='utf8', newline='').read()
def wr(p, s): io.open(os.path.join(R, p), 'w', encoding='utf8', newline='').write(s)
def sub(s, old, new, p=''):
    n = s.count(old); assert n == 1, (p, n, old[:90]); return s.replace(old, new)

for p in ['malovani-na-oblicej.html', 'airbrush-malovani.html', 'avengers.html', 'fotokoutek.html', 'penova-party.html']:
    s = rd(p)
    s = sub(s, "@media(max-width:900px){.fkbody{margin:0 12px 12px}.fkbody::after{top:14px;right:14px}}",
""".fkpack.in:hover{box-shadow:0 0 0 2px rgba(255,255,255,.45),0 0 0 7px rgba(var(--accs),.7),0 0 44px rgba(var(--accs),.4),0 34px 74px rgba(20,12,52,.46)}
@media(min-width:901px){.fkshots{align-self:stretch}.fkrail,.fkrail figure{height:100%}.fkrail img{max-height:none;height:100%;min-height:440px}}
@media(max-width:900px){.fkbody{margin:0 12px 12px}.fkbody::after{top:14px;right:14px}}""", p)
    wr(p, s)

h = rd('hry.html')
h = sub(h, ".pg-head .pg-note b{color:#FFD23F;font-weight:800}",
        ".pg-head .pg-note b{color:#FFD23F;font-weight:800;padding:1px 9px;border-radius:9px;background:rgba(58,38,114,.72);box-shadow:0 0 0 1.5px rgba(255,255,255,.55);text-shadow:none}", 'hry')
wr('hry.html', h)

for p in ['balicek-start.html', 'balicek-plus.html', 'balicek-max.html']:
    s = rd(p)
    s = sub(s, ".ptile p{font-size:.94rem;font-weight:700;line-height:1.5}", ".ptile p{font-size:.94rem;font-weight:700;line-height:1.5;margin-bottom:14px}", p)
    wr(p, s)

x = rd('index.html')
x = sub(x, '<g class="dn-cheek" fill="#FF8A6B" opacity="0" stroke="none"><ellipse cx="300" cy="214" rx="16" ry="9"/></g>', '<g class="dn-cheek" opacity="0"></g>', 'index')
wr('index.html', x)
c = rd('assets/css/intro.css')
c = c.rstrip('\n') + '\n/* 2026-12-11: ROAR v pravém horním rohu karty – nepřekrývá tlamu T-Rexe na fotce */\n.dino-intro .di-roar{top:-30px;right:-38px}\n@media(max-width:700px){.dino-intro .di-roar{top:-24px;right:-14px}}\n'
wr('assets/css/intro.css', c)
x = rd('index.html'); x = sub(x, 'intro.css?v=4', 'intro.css?v=5', 'index'); wr('index.html', x)
print('ok')
