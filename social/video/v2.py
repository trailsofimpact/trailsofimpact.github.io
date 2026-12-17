from common import page, topo, L, A, HERE
from endcard import endcard, endjs
# serpentin : 5 rangées, virages arrondis, se termine sur l'anneau « L'école »
rows = [1560, 1420, 1280, 1140, 1000]; xl, xr, r = 150, 870, 70
d = f'M {xl} {rows[0]} L {xr} {rows[0]} '
for i in range(1, len(rows)):
    if i % 2 == 1:
        d += f'A {r} {r} 0 0 0 {xr} {rows[i]} L {xl if i < len(rows)-1 else 760} {rows[i]} '
    else:
        d += f'A {r} {r} 0 0 1 {xl} {rows[i]} L {xr} {rows[i]} '
body = f"""
<div class="sc" id="sa" style="background:var(--cream)">
  {topo('#C96E4B', .12)}
  <div class="abs lab" style="left:72px;top:150px;color:var(--lat)">Togo · rentrée 2021</div>
  <div class="abs bc" id="a-h" style="left:68px;top:226px;font-size:100px;color:var(--forest)">{L('Un point pour','chaque enfant.')}</div>
  <div class="abs bc" id="a-n" style="left:58px;top:430px;font-size:380px;color:var(--lat);transform-origin:0 60%">1</div>
  <div class="abs fr" id="a-s" style="left:72px;top:770px;font-size:70px;color:var(--forest)">{L('enfants sont allés à l’école.')}</div>
  <svg class="abs" style="left:0;top:0" width="1080" height="1920"><path id="a-path" fill="none" d="{d}"/><g id="a-g" fill="#C96E4B"></g></svg>
  <div class="abs" id="a-ringb" style="left:842px;top:1000px;width:96px;height:96px;border-radius:50%;border:6px solid var(--lat)"></div>
  <div class="abs" id="a-ring" style="left:842px;top:1000px;width:84px;height:84px;border-radius:50%;border:22px solid var(--forest);background:var(--cream)"></div>
  <div class="abs bc" id="a-l" style="left:842px;top:915px;font-size:46px;color:var(--forest);letter-spacing:.1em;white-space:nowrap">L’école</div>
</div>

<div class="sc" id="sb" style="background:var(--forest)">
  {topo('#F6F1EA', .07, 'topo2')}
  <div class="abs lab" style="left:72px;top:150px;color:var(--yel)">Région de Kpalimé · Togo</div>
  <div class="abs bc" id="b-h" style="left:66px;top:250px;font-size:200px;color:var(--cream)">{L('Rentrée','2021.')}</div>
  <div class="abs" id="b-ph" style="left:0;top:640px;width:1080px;height:640px;overflow:hidden">
    <div id="b-img" style="position:absolute;inset:0;background:url({A}sacs.jpg) center 40%/cover"></div>
  </div>
  <div class="abs fr" id="b-s" style="left:72px;top:1330px;font-size:66px;color:var(--cream);width:900px">{L('« Le chemin de l’école','pour tous. »')}</div>
</div>

<div class="sc" id="sc" style="background:var(--cream)">
  {topo('#C96E4B', .12, 'topo2')}
  <div class="abs bc" id="c-h" style="left:66px;top:220px;font-size:150px;color:var(--forest)">{L('Entre un enfant','et l’école,','il y a <b style="color:var(--lat)">un chemin.</b>')}</div>
  <div class="abs b" id="c-o" style="left:72px;top:760px;font-size:56px;color:var(--forest);line-height:1.18">
    <div class="ob"><i></i>Des frais de scolarité<br>trop lourds.</div>
    <div class="ob"><i></i>Des fournitures<br>qui manquent.</div>
    <div class="ob"><i></i>De l’eau à aller chercher,<br>avant la classe.</div>
  </div>
</div>

<div class="sc" id="sd" style="background:var(--lat)">
  {topo('#F6F1EA', .09)}
  <div class="abs fr" id="d-h" style="left:70px;top:300px;font-size:120px;color:var(--cream)">{L('Prochaine étape :')}</div>
  <div class="abs bc" id="d-s" style="left:66px;top:470px;color:var(--forest)"><div style="font-size:210px">{L('L’eau','potable')}</div><div style="font-size:122px;margin-top:10px;white-space:nowrap">{L('à Govié‑Akpato.')}</div></div>
  <div class="abs b" id="d-f" style="left:72px;top:1080px;font-size:46px;color:var(--cream)">Premier projet à l’étude, près de Kpalimé.</div>
</div>
{endcard()}
"""
css = """.ob{position:relative;padding-left:62px;margin-bottom:44px}.ob i{position:absolute;left:4px;top:18px;width:26px;height:26px;background:var(--yel);transform:rotate(45deg);box-shadow:0 0 0 4px var(--forest)}"""
script = r"""
let D=[], path, LP, N=106;
function init(){ path=$('#a-path'); LP=path.getTotalLength();
  const g=$('#a-g'); for(let i=0;i<N;i++){ const p=path.getPointAtLength(i*(LP-40)/(N-1)); const c=document.createElementNS('http://www.w3.org/2000/svg','circle'); c.setAttribute('cx',p.x); c.setAttribute('cy',p.y); g.appendChild(c); D.push(c) } }
function render(t){
  grain(t);
  scene($('#sa'),t,0,3.75,0);
  lines('#a-h',t,-1);
  const cnt=1+105*E.inOut(P(t,0,2.35)), n=Math.round(cnt);
  $('#a-n').textContent=n; const bump=P(t,2.35,.35); $('#a-n').style.transform=`scale(${1+.08*Math.sin(Math.PI*bump)})`;
  D.forEach((c,i)=>{ const born=i<n; const age=born? (t - (i/105)*2.35):0; const k=born?E.outBack(Math.min(1,Math.max(0,age/.14))):0; c.setAttribute('r',born?Math.max(0,11*k):0) });
  pop($('#a-ring'),t,2.3,.5,.2); const br=P(t,2.4,.7); $('#a-ringb').style.opacity=br>0&&br<1?1-br:0; $('#a-ringb').style.transform=`translate(-50%,-50%) scale(${1+br*1.8})`;
  const lk=E.outExpo(P(t,2.45,.4)); $('#a-l').style.opacity=lk; $('#a-l').style.transform=`translate(-50%,0) translateY(${(1-lk)*30}px)`;
  lines('#a-s',t,2.5);
  scene($('#sb'),t,3.75,6.0);
  lines('#b-h',t,3.85,.1); const z=P(t,3.75,2.5); $('#b-img').style.transform=`scale(${1.04+.1*z}) translateX(${-18*z}px)`;
  $('#b-ph').style.clipPath=`inset(0 ${(1-E.outExpo(P(t,3.95,.55)))*100}% 0 0)`; lines('#b-s',t,4.5,.12);
  scene($('#sc'),t,6.0,9.15);
  lines('#c-h',t,6.1,.11); $$('#c-o .ob').forEach((o,i)=>fade(o,t,6.9+i*.45,.35,36));
  scene($('#sd'),t,9.15,11.1);
  lines('#d-h',t,9.25,.12); lines('#d-s',t,9.45,.09); fade($('#d-f'),t,10.0,.4,24);
  """ + endjs('se', 11.1, 12.7) + r"""
}
"""
open(str(HERE / 'build' / 'v2.html'), 'w').write(page(body, script, css)); print('ok')
