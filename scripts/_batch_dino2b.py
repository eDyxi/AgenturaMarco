# Dávka 2b: T-Rex proporce (hluboká lebka, kratší vysoký čenich, silný krk, jedno oko pod těžkým obočím)
import io, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(p): return io.open(os.path.join(R, p), encoding='utf8', newline='').read()
def wr(p, s): io.open(os.path.join(R, p), 'w', encoding='utf8', newline='').write(s)

T = lambda pts, d: ''.join(f'M{x} {y}l5 {13*d} 5 {-12*d}Z' for x, y in pts)
teethU = T([(104,217),(120,218),(136,219),(152,221),(168,223),(184,225),(200,227),(216,230),(232,233),(248,237)], 1)
teethL = ''.join(f'M{x} {y}l4-11 4 10Z' for x, y in [(116,292),(132,304),(150,311),(168,314),(186,315),(204,313),(222,310),(240,305),(258,297),(274,287)])
SK = 'M330 250C350 214 352 160 334 126C318 98 280 86 248 92C236 94 226 100 218 108C190 118 140 128 108 140C84 150 72 168 74 188C76 204 84 214 98 216C150 220 210 228 262 240C284 246 306 252 330 250Z'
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
    <path d="M180 400C182 350 192 300 210 266L330 248C344 300 342 350 336 400Z" fill="url(#dnD)"/>
    <path d="M210 272C200 310 192 356 190 400H240C238 356 242 312 256 270Z" fill="#C0716A" opacity=".45" stroke="none"/>
    <path d="M316 272c-14 10-18 26-14 40M328 312c-14 8-20 22-16 38M224 300c10 5 22 6 32 4M220 322c10 5 22 6 32 4" stroke="#3E1418" stroke-width="6" opacity=".4"/>
    <g class="dn-m2">
      <path d="M98 218C150 222 210 230 262 242L306 256C270 300 210 318 150 314C120 310 104 292 100 268Z" fill="url(#dnO)"/>
      <path d="M140 300C172 282 232 280 272 292C240 312 180 318 140 300Z" fill="#C24E58" stroke="none"/>
      <path d="M100 268C104 300 120 322 148 328C204 340 264 324 294 298C312 282 324 266 330 250L306 256C270 300 210 318 150 314C122 310 106 294 100 268Z" fill="url(#dnG)"/>
      <path d="M100 268C106 294 122 310 150 314C210 318 270 300 306 256" stroke="#E58A55" stroke-width="5"/>
      <path d="{teethL}" fill="#F3EAD2" stroke-width="1.8"/>
    </g>
    <g class="dn-m1">
      <path d="M98 218C92 228 96 244 112 250C160 268 230 282 280 278C306 276 324 264 330 250L262 242C210 230 150 222 98 218Z" fill="url(#dnG)"/>
      <path d="M104 224C150 228 210 236 262 248" stroke="#E58A55" stroke-width="5"/>
      <path d="M150 256c30 10 70 16 110 14" stroke="#3E1418" stroke-width="3" opacity=".45"/>
    </g>
    <path d="{SK}" fill="url(#dnG)"/>
    <path d="{SK}" fill="url(#dnSc)" stroke="none" opacity=".55"/>
    <path d="M306 126c-6 14-6 30 0 44M322 140c-6 14-6 28 0 40M296 190c-4 10-4 22 0 32" stroke="#3E1418" stroke-width="6" opacity=".45"/>
    <path d="M128 136C178 116 240 96 300 104" stroke="#fff" stroke-width="10" opacity=".13"/>
    <path d="M150 178c24 4 50 10 74 18" stroke="#3E1418" stroke-width="3" opacity=".35"/>
    <path d="M74 196C76 208 84 216 98 218C150 222 210 230 262 242L260 232C210 222 150 214 102 208C88 206 78 202 74 196Z" fill="url(#dnM)" stroke-width="2.5"/>
    <path d="{teethU}" fill="#F3EAD2" stroke-width="1.8"/>
    <ellipse cx="94" cy="160" rx="8" ry="4.5" transform="rotate(-32 94 160)" fill="#2A0C0C" stroke="none"/>
    <g class="dn-cheek" fill="#FF8A6B" opacity="0" stroke="none"><ellipse cx="300" cy="214" rx="16" ry="9"/></g>
    <ellipse cx="264" cy="154" rx="27" ry="22" fill="#3E1418" opacity=".5" stroke="none"/>
    <g class="dn-eye"><ellipse cx="264" cy="156" rx="19" ry="17" fill="url(#dnE)" stroke-width="3.5"/><g class="dn-pupil" stroke="none"><ellipse cx="267" cy="157" rx="4" ry="13" fill="#1A0807"/><circle cx="259" cy="150" r="3.4" fill="#fff" opacity=".8"/></g><ellipse class="dn-lid r" cx="264" cy="156" rx="21" ry="19" fill="url(#dnG)"/></g>
    <path class="dn-brow r" d="M232 134c14-13 44-15 64-3" stroke="#3A1214" stroke-width="11"/>
    <path d="M184 328C226 342 290 338 338 322L340 350C292 368 226 370 182 356Z" fill="#6B4A2B" stroke-width="3.5"/>
    <path d="M186 336C228 350 290 346 338 330" stroke="#8C6640" stroke-width="2.5"/>
    <g fill="#D9B45A" stroke-width="2"><circle cx="202" cy="346" r="4.5"/><circle cx="230" cy="352" r="4.5"/><circle cx="258" cy="353" r="4.5"/><circle cx="286" cy="349" r="4.5"/><circle cx="314" cy="341" r="4.5"/></g>
    <g><path d="M258 356a8 8 0 1 1 0 16a8 8 0 1 1 0-16ZM254 380a6 10 0 1 1 0 .1ZM246 398a10 5 0 1 1 0 .1Z" stroke="#2A1210" stroke-width="7"/><path d="M258 356a8 8 0 1 1 0 16a8 8 0 1 1 0-16ZM254 380a6 10 0 1 1 0 .1ZM246 398a10 5 0 1 1 0 .1Z" stroke="#B9C1C9" stroke-width="3.5"/></g>
</svg>'''
s = rd('index.html')
m = re.findall(r'<svg class="dn-hs".*?</svg>', s, re.S)
assert len(m) == 1, len(m)
s = s.replace(m[0], HEAD)
old = '<path d="M300 400C304 352 316 300 334 262L378 272C368 312 360 356 362 400Z" fill="url(#dnG)"/>'
assert s.count(old) == 1
s = s.replace(old, '<path d="M308 400C312 352 322 300 338 264L374 272C364 312 358 356 360 400Z" fill="url(#dnG)"/>')
wr('index.html', s)
print('ok')
