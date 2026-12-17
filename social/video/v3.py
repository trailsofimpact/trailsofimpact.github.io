from common import page, topo, L, A, HERE
from endcard import endcard, endjs
from PIL import Image
# portrait : tête et épaules dans un cercle de 560 px
W, H = Image.open(str(HERE / 'assets' / 'portrait.jpg')).size
side, cx, cy, D = 860, 571, 660, 560
k = D / side
bgsize = f'{W*k:.0f}px {H*k:.0f}px'; bgpos = f'{-(cx-side/2)*k:.0f}px {-(cy-side/2)*k:.0f}px'
def bib(n, label, x, y, idn):
    return f'<div class="bib" id="{idn}" style="left:{x}px;top:{y}px"><div class="hd">Comité fondateur</div><div class="no">{n}</div><div class="ft">{label}</div><i style="left:18px;top:80px"></i><i style="right:18px;top:80px"></i><i style="left:18px;bottom:18px"></i><i style="right:18px;bottom:18px"></i></div>'
body = f"""
<div class="sc" id="sa" style="background:var(--yel)">
  {topo('#1B3A30', .08)}
  <div class="abs lab" style="left:72px;top:150px;color:var(--forest)">Trails of Impact · Fribourg</div>
  <div class="abs bc" id="a-h" style="left:66px;top:230px;color:var(--forest)">
    <div style="font-size:112px">{L('Je crée une association.')}</div>
    <div style="font-size:178px;margin-top:22px;white-space:nowrap">{L('Il me manque','<b style="color:var(--lat)">2 personnes.</b>')}</div>
  </div>
  <svg class="abs" style="left:0;top:0" width="1080" height="1920"><g id="a-g" fill="#1B3A30"><path id="a-path" fill="none" d="M -40 1500 C 120 1470 200 1380 240 1300"/></g></svg>
  {bib('2','Trésorerie',400,1150,'a-b2')}{bib('3','Secrétariat',735,1185,'a-b3')}
</div>

<div class="sc" id="sb" style="background:var(--forest)">
  {topo('#F6F1EA', .07, 'topo2')}
  <div class="abs lab" style="left:72px;top:150px;color:var(--yel)">Dossard n°2</div>
  <div class="abs bc" id="b-h" style="left:66px;top:230px;font-size:168px;color:var(--cream);white-space:nowrap">{L('Trésorier·ère')}</div>
  <div class="abs b" id="b-o" style="left:72px;top:520px;font-size:60px;color:var(--cream);line-height:1.15">
    <div class="ob"><i></i>Tenir les comptes.</div><div class="ob"><i></i>Préparer le budget.</div><div class="ob"><i></i>Publier les chiffres.</div>
  </div>
  {bib('2','Trésorerie',720,1170,'b-b')}
</div>

<div class="sc" id="sc" style="background:var(--lat)">
  {topo('#F6F1EA', .09)}
  <div class="abs lab" style="left:72px;top:150px;color:var(--cream)">Dossard n°3</div>
  <div class="abs bc" id="c-h" style="left:66px;top:230px;font-size:168px;color:var(--forest);white-space:nowrap">{L('Secrétaire')}</div>
  <div class="abs b" id="c-o" style="left:72px;top:520px;font-size:60px;color:var(--cream);line-height:1.15">
    <div class="ob"><i></i>Rédiger les procès-verbaux.</div><div class="ob"><i></i>Tenir la liste des membres.</div><div class="ob"><i></i>Gérer le courrier.</div>
  </div>
  {bib('3','Secrétariat',720,1170,'c-b')}
</div>

<div class="sc" id="sd" style="background:var(--cream)">
  {topo('#C96E4B', .12, 'topo2')}
  <div class="abs bc" id="d-h" style="left:66px;top:250px;font-size:150px;color:var(--forest)">{L('Pas besoin','d’être expert·e.')}</div>
  <div class="abs fr" id="d-f" style="left:72px;top:600px;font-size:92px;color:var(--lat);width:920px">{L('De la rigueur,','et l’envie de tenir','la distance.')}</div>
  <div class="abs" id="d-c" style="left:72px;top:1020px;width:900px;display:flex;flex-wrap:wrap;gap:20px">
    <span class="chip">Bénévole</span><span class="chip">Quelques heures par mois</span><span class="chip">Fribourg et environs</span>
  </div>
</div>

<div class="sc" id="se" style="background:var(--forest)">
  {topo('#F6F1EA', .06)}
  <div class="abs" id="e-ph" style="left:540px;top:640px;width:{D}px;height:{D}px;border-radius:50%;background:url({A}portrait.jpg) {bgpos}/{bgsize} no-repeat;box-shadow:0 0 0 18px var(--cream)"></div>
  <div class="abs fr" id="e-n" style="left:0;right:0;top:972px;text-align:center;font-size:62px;color:var(--cream)">{L('Victoria, fondatrice')}</div>
  <div class="abs bc" id="e-h" style="left:0;right:0;top:1076px;text-align:center;font-size:150px;color:var(--yel)">{L('Tu cours','avec nous ?')}</div>
  <div class="abs b" id="e-c" style="left:0;right:0;top:1370px;text-align:center;font-size:44px;color:var(--cream);line-height:1.4">Écris-moi en message privé<br><span style="border-bottom:4px solid var(--yel)">victoria@trailsofimpact.org</span></div>
</div>
{endcard('sf')}
"""
css = """.ob{position:relative;padding-left:62px;margin-bottom:34px}.ob i{position:absolute;left:4px;top:20px;width:26px;height:26px;background:var(--yel);transform:rotate(45deg)}
.chip{font-family:'BC';font-weight:700;text-transform:uppercase;letter-spacing:.1em;font-size:38px;color:var(--forest);border:4px solid var(--forest);border-radius:999px;padding:12px 30px 10px}"""
script = r"""
let A=[], pa, LA;
function init(){ pa=$('#a-path'); LA=pa.getTotalLength(); for(let i=0;i<14;i++){const c=document.createElementNS('http://www.w3.org/2000/svg','circle'); c.setAttribute('r',10); $('#a-g').appendChild(c); A.push(c)} }
function swing(el,t,base,amp,ph){ el.style.transform=`translate(-50%,-50%) rotate(${base+amp*Math.sin(t*3.1+ph)}deg)` }
function render(t){
  grain(t);
  scene($('#sa'),t,0,2.6,0); lines('#a-h',t,-1);
  const gap=34, off=(t*90)%gap; A.forEach((c,i)=>{const d=i*gap+off; if(d>LA){c.setAttribute('r',0);return} const p=pa.getPointAtLength(d); c.setAttribute('cx',p.x);c.setAttribute('cy',p.y);c.setAttribute('r',10)});
  swing($('#a-b2'),t,-7,2.2,0); swing($('#a-b3'),t,6,2.4,1.3);
  if(t<.5){ const k=E.outBack(P(t,0,.5)); $('#a-b3').style.transform=`translate(-50%,-50%) translateY(${(1-k)*120}px) rotate(${6+ (1-k)*14}deg)` }
  scene($('#sb'),t,2.6,4.95); lines('#b-h',t,2.7); $$('#b-o .ob').forEach((o,i)=>fade(o,t,3.05+i*.28,.3,30)); pop($('#b-b'),t,2.85,.55,.6,-24,-8,500);
  scene($('#sc'),t,4.95,7.3); lines('#c-h',t,5.05); $$('#c-o .ob').forEach((o,i)=>fade(o,t,5.4+i*.28,.3,30)); pop($('#c-b'),t,5.2,.55,.6,22,7,500);
  scene($('#sd'),t,7.3,9.75); lines('#d-h',t,7.4,.1); lines('#d-f',t,7.85,.1); $$('#d-c .chip').forEach((c,i)=>fade(c,t,8.5+i*.15,.3,24));
  scene($('#se'),t,9.75,12.5); pop($('#e-ph'),t,9.85,.6,.5); lines('#e-n',t,10.15); lines('#e-h',t,10.35,.12); fade($('#e-c'),t,10.8,.4,24);
  """ + endjs('sf', 12.5, 14.0) + r"""
}
"""
open(str(HERE / 'build' / 'v3.html'), 'w').write(page(body, script, css)); print('ok', bgsize, bgpos)
