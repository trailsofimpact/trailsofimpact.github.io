# Moteur commun des vidéos Trails of Impact : fonds, typographies, animation pilotée par t.
import re, pathlib
HERE = pathlib.Path(__file__).resolve().parent
FONTS = (HERE.parent.parent / 'site' / 'assets' / 'fonts').as_uri() + '/'
A = (HERE / 'assets').as_uri() + '/'
TOPO = {k: re.sub(r'^<svg[^>]*>|</svg>$', '', open(HERE / 'assets' / f'{k}.svg').read()) for k in ('topo', 'topo2')}

CSS = f"""
@font-face{{font-family:'BC';font-weight:700;src:url({FONTS}barlow-condensed-700.woff2) format('woff2')}}
@font-face{{font-family:'BC';font-weight:600;src:url({FONTS}barlow-condensed-600.woff2) format('woff2')}}
@font-face{{font-family:'B';font-weight:500;src:url({FONTS}barlow-500.woff2) format('woff2')}}
@font-face{{font-family:'B';font-weight:600;src:url({FONTS}barlow-600.woff2) format('woff2')}}
@font-face{{font-family:'F';font-style:normal;font-weight:100 900;src:url({FONTS}fraunces-var.woff2) format('woff2')}}
@font-face{{font-family:'F';font-style:italic;font-weight:100 900;src:url({FONTS}fraunces-var-italic.woff2) format('woff2')}}
:root{{--forest:#1B3A30;--lat:#C96E4B;--cream:#F6F1EA;--yel:#F2C230;--ink:#13271F}}
*{{box-sizing:border-box}}
html,body{{margin:0;background:#000}}
#stage{{position:relative;width:1080px;height:1920px;overflow:hidden;background:var(--forest)}}
.sc{{position:absolute;inset:0;overflow:hidden;display:none}}
.abs{{position:absolute}}
.topo{{position:absolute;inset:-40px;width:1160px;height:2000px}}
.topo svg{{width:100%;height:100%}}
.bc{{font-family:'BC';font-weight:700;text-transform:uppercase;line-height:.86;letter-spacing:-.004em}}
.lab{{font-family:'BC';font-weight:600;text-transform:uppercase;letter-spacing:.22em;font-size:31px}}
.lab::before{{content:'';display:inline-block;width:64px;height:6px;margin:0 20px 7px 0;background:radial-gradient(circle,currentColor 2.6px,transparent 3px) 0 0/12.8px 6px repeat-x}}
.fr{{font-family:'F';font-style:italic;font-weight:480;font-variation-settings:'opsz' 144;letter-spacing:-.01em;line-height:1.02}}
.fn{{font-family:'F';font-style:normal;font-weight:560;font-variation-settings:'opsz' 144;letter-spacing:-.015em;line-height:1}}
.b{{font-family:'B';font-weight:600}}
.ln{{display:block;overflow:hidden;padding-bottom:.06em;margin-bottom:-.06em}}
.ln>span{{display:inline-block;will-change:transform}}
#grain{{position:absolute;inset:0;pointer-events:none;background:url({A}grain.png);mix-blend-mode:overlay;opacity:.13;z-index:50}}
.bib{{position:absolute;width:360px;height:450px;background:var(--cream);border-radius:22px;box-shadow:0 22px 40px rgba(10,20,15,.28);overflow:hidden}}
.bib .hd{{height:64px;background:var(--yel);color:var(--forest);font-family:'BC';font-weight:700;font-size:27px;letter-spacing:.16em;display:flex;align-items:center;justify-content:center;text-transform:uppercase}}
.bib .no{{font-family:'BC';font-weight:700;color:var(--forest);font-size:300px;line-height:1;text-align:center;margin-top:6px}}
.bib .ft{{position:absolute;left:0;right:0;bottom:34px;text-align:center;font-family:'BC';font-weight:700;font-size:40px;letter-spacing:.14em;color:var(--forest);text-transform:uppercase}}
.bib i{{position:absolute;width:16px;height:16px;border-radius:50%;background:var(--lat);box-shadow:inset 0 -2px 0 rgba(0,0,0,.25)}}
"""

JS = r"""
const E={outExpo:x=>x>=1?1:1-Math.pow(2,-10*x),outCubic:x=>1-Math.pow(1-x,3),inOut:x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,
 outBack:x=>{const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)},outQuart:x=>1-Math.pow(1-x,4)};
const P=(t,a,d)=>Math.min(1,Math.max(0,(t-a)/d));
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
// scène visible entre a et b, entrée par un volet qui monte
function scene(el,t,a,b,wipe=.2){ if(t<a||t>=b+.24){el.style.display='none';return} el.style.display='block';
  const k=E.inOut(P(t,a,wipe)); el.style.clipPath=k<1?`inset(${(1-k)*100}% 0 0 0)`:'none'; el.style.zIndex=Math.round(a*10)+1 }
// lignes de texte qui montent depuis leur masque
function lines(sel,t,start,step=.09,dur=.42){ $$(sel+' .ln>span').forEach((s,i)=>{const k=E.outExpo(P(t,start+i*step,dur)); s.style.transform=`translateY(${(1-k)*105}%)`}) }
function pop(el,t,start,dur=.5,from=.4,rot0=0,rot1=0,dy=0){ const x=P(t,start,dur), k=E.outBack(x);
  el.style.opacity=x>0?Math.min(1,x*5):0; const s=from+(1-from)*k; el.style.transform=`translate(-50%,-50%) translateY(${(1-E.outCubic(x))*dy}px) rotate(${rot0+(rot1-rot0)*E.outCubic(x)}deg) scale(${s})` }
function fade(el,t,start,dur=.3,dy=30){ const k=E.outCubic(P(t,start,dur)); el.style.opacity=k; el.style.transform=`translateY(${(1-k)*dy}px)` }
// points le long d'un tracé SVG
function dotsOn(path,gap,r,cls){ const L=path.getTotalLength(), n=Math.floor(L/gap), g=path.parentNode, out=[];
  for(let i=0;i<=n;i++){ const p=path.getPointAtLength(i*gap); const c=document.createElementNS('http://www.w3.org/2000/svg','circle');
    c.setAttribute('cx',p.x);c.setAttribute('cy',p.y);c.setAttribute('r',r);c.setAttribute('class',cls||'');g.appendChild(c);out.push(c)} return out }
function grain(t){ const g=$('#grain'); const f=Math.floor(t*30); g.style.backgroundPosition=`${(f*137)%512}px ${(f*271)%512}px` }
"""

def page(body, script, extra_css=''):
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}{extra_css}</style></head>
<body><div id="stage">{body}<div id="grain"></div></div>
<script>{JS}
{script}
window.__ready = document.fonts.ready.then(()=>Promise.all([...document.images].map(i=>i.decode().catch(()=>0)))).then(()=>{{ if(window.init) init(); render(0); return true }});
</script></body></html>"""

def topo(color, opacity, key='topo', extra=''):
    return f'<div class="topo" style="color:{color};opacity:{opacity};{extra}"><svg viewBox="0 0 1080 1920" preserveAspectRatio="xMidYMid slice">{TOPO[key]}</svg></div>'

def L(*parts):
    """Lignes de texte masquées : L('NOS','STATUTS') -> spans animables."""
    return ''.join(f'<span class="ln"><span>{p}</span></span>' for p in parts)
