from common import page, topo, L, A, HERE
body = f"""
<div class="sc" id="sa" style="background:var(--forest)">
  {topo('#F6F1EA', .075)}
  <div class="abs lab" style="left:72px;top:168px;color:var(--yel)">Carnet de route · décembre 2026</div>
  <div class="abs bc" id="a-h" style="left:64px;top:282px;font-size:262px;color:var(--cream);transform-origin:0 0">{L('Nos','statuts','sont','<b style="color:var(--yel)">prêts.</b>')}</div>
  <svg class="abs" style="left:0;top:0" width="1080" height="1920"><g id="a-g" fill="#C96E4B"><path id="a-path" fill="none" d="M -40 1800 C 150 1790 300 1730 400 1640 S 540 1470 640 1420"/></g></svg>
  <div class="abs" id="a-stamp" style="left:800px;top:1395px;width:330px;height:330px;border-radius:50%;background:var(--lat);color:var(--cream);display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 0 0 10px var(--forest),0 0 0 17px var(--lat)">
    <div class="bc" style="font-size:33px;font-weight:600;letter-spacing:.14em">Point de passage</div>
    <div class="bc" style="font-size:156px;line-height:.92">N°1</div>
    <div class="bc" style="font-size:33px;font-weight:600;letter-spacing:.24em">franchi</div>
  </div>
</div>

<div class="sc" id="sb" style="background:var(--cream)">
  {topo('#C96E4B', .13, 'topo2')}
  <div class="abs lab" style="left:72px;top:150px;color:var(--lat);z-index:3">Notre parcours</div>
  <div class="abs" id="b-cam" style="left:0;top:0;width:1080px;height:1920px;transform-origin:0 0">
  <svg class="abs" style="left:0;top:0" width="1080" height="1920">
    <path id="b-path0" fill="none" d="M 250 1760 C 250 1690 250 1620 250 1560"/>
    <path id="b-path1" fill="none" d="M 250 1560 C 250 1400 330 1330 330 1170"/>
    <path id="b-path2" fill="none" d="M 330 1170 C 330 1010 250 940 250 780 C 250 620 330 560 330 400"/>
    <g id="b-g0" fill="#C96E4B"></g><g id="b-g1" fill="#C96E4B"></g><g id="b-g2" fill="#1B3A30"></g>
    <circle id="b-run" r="15" fill="#F2C230" stroke="#1B3A30" stroke-width="5"/>
  </svg>
  <div class="abs" id="cp0" style="left:250px;top:1560px;width:46px;height:46px;border-radius:50%;background:var(--forest);box-shadow:inset 0 0 0 14px var(--forest),inset 0 0 0 46px var(--cream)"></div>
  <div class="abs" id="cp1b" style="left:330px;top:1170px;width:80px;height:80px;border-radius:50%;border:6px solid var(--yel)"></div>
  <div class="abs" id="cp1" style="left:330px;top:1170px;width:76px;height:76px;border-radius:50%;background:var(--yel);border:9px solid var(--forest)"></div>
  <div class="abs" id="cp2" style="left:250px;top:780px;width:46px;height:46px;border-radius:50%;border:7px solid var(--forest);background:var(--cream)"></div>
  <div class="abs" id="cp3" style="left:330px;top:400px;width:70px;height:70px;border-radius:50%;border:18px solid var(--forest);background:var(--cream)"></div>
  <div class="abs" id="l0" style="left:420px;top:1500px;width:520px"><div class="bc" style="font-size:54px;color:var(--lat);letter-spacing:.04em">2021 · Togo</div><div class="fr" style="font-size:54px;color:var(--forest);margin-top:8px">106 enfants à l’école.</div></div>
  <div class="abs" id="l1" style="left:420px;top:1110px;width:520px"><div class="bc" style="font-size:54px;color:var(--lat);letter-spacing:.04em">Décembre 2026</div><div class="fr" style="font-size:58px;color:var(--forest);margin-top:8px">Nos statuts <span style="position:relative;white-space:nowrap"><span id="mark" style="position:absolute;left:-6px;right:-6px;bottom:4px;height:30px;background:var(--yel);transform-origin:0 50%;z-index:-1"></span>sont prêts.</span></div></div>
  <div class="abs" id="l2" style="left:420px;top:722px;width:520px"><div class="bc" style="font-size:54px;color:var(--lat);letter-spacing:.04em">Prochain point</div><div class="fr" style="font-size:50px;color:var(--forest);margin-top:8px">L’assemblée constitutive.</div></div>
  <div class="abs" id="l3" style="left:420px;top:342px;width:520px"><div class="bc" style="font-size:54px;color:var(--lat);letter-spacing:.04em">Premier projet</div><div class="fr" style="font-size:50px;color:var(--forest);margin-top:8px">L’eau potable à Govié‑Akpato.</div></div>
  </div>
</div>

<div class="sc" id="sc" style="background:var(--lat)">
  {topo('#F6F1EA', .09)}
  <div class="abs bc" id="c-h" style="left:68px;top:196px;color:var(--cream)">
    <div style="font-size:76px">{L('Pour le prochain point,')}</div>
    <div style="font-size:156px;margin-top:6px">{L('il nous manque')}</div>
    <div style="font-size:212px;color:var(--forest);margin-top:8px;white-space:nowrap">{L('2 dossards.')}</div>
  </div>
  <div class="bib" id="bib2" style="left:290px;top:1070px"><div class="hd">Comité fondateur</div><div class="no">2</div><div class="ft">Trésorerie</div><i style="left:18px;top:80px"></i><i style="right:18px;top:80px"></i><i style="left:18px;bottom:18px"></i><i style="right:18px;bottom:18px"></i></div>
  <div class="bib" id="bib3" style="left:745px;top:1110px"><div class="hd">Comité fondateur</div><div class="no">3</div><div class="ft">Secrétariat</div><i style="left:18px;top:80px"></i><i style="right:18px;top:80px"></i><i style="left:18px;bottom:18px"></i><i style="right:18px;bottom:18px"></i></div>
  <div class="abs b" id="c-f" style="left:72px;top:1420px;font-size:42px;color:var(--cream)">Bénévoles · Fribourg et environs</div>
</div>

<div class="sc" id="sd" style="background:var(--yel)">
  {topo('#1B3A30', .08, 'topo2')}
  <div class="abs bc" id="d-h" style="left:66px;top:290px;font-size:224px;color:var(--forest)">{L('Quelques','heures','par mois,')}</div>
  <div class="abs fr" id="d-f" style="left:72px;top:900px;font-size:128px;color:var(--forest)">{L('à Fribourg.')}</div>
  <div class="abs b" id="d-c" style="left:74px;top:1170px;font-size:50px;color:var(--forest);line-height:1.35">Écris-nous en message privé<br><span style="border-bottom:5px solid var(--forest)">victoria@trailsofimpact.org</span></div>
</div>

<div class="sc" id="se" style="background:var(--forest)">
  {topo('#F6F1EA', .06, 'topo2')}
  <img id="e-logo" class="abs" src="{A}logo-mark.png" style="left:540px;top:730px;width:300px">
  <div class="abs bc" id="e-n" style="left:0;right:0;top:930px;text-align:center;font-size:92px;color:var(--cream);letter-spacing:.06em">{L('Trails of Impact')}</div>
  <div class="abs fr" id="e-t" style="left:0;right:0;top:1040px;text-align:center;font-size:70px;color:var(--lat)">{L('Un chemin à la fois.')}</div>
  <div class="abs b" id="e-u" style="left:0;right:0;top:1176px;text-align:center;font-size:42px;color:var(--cream);opacity:.8">trailsofimpact.org</div>
</div>
"""
script = r"""
let A=[],B0=[],B1=[],B2=[]; let pathA,pb1,pb2,LA;
function init(){
  pathA=$('#a-path'); LA=pathA.getTotalLength();
  for(let i=0;i<40;i++){const c=document.createElementNS('http://www.w3.org/2000/svg','circle');c.setAttribute('r',10);$('#a-g').appendChild(c);A.push(c)}
  B0=dotsOn($('#b-path0'),30,9); B1=dotsOn($('#b-path1'),30,9); B2=dotsOn($('#b-path2'),30,6.5);
  B0.forEach(c=>$('#b-g0').appendChild(c)); B1.forEach(c=>$('#b-g1').appendChild(c)); B2.forEach(c=>$('#b-g2').appendChild(c));
  $('#b-g0').parentNode.appendChild($('#b-run'));
  pb1=$('#b-path1');
}
function render(t){
  grain(t);
  // A — une seule phrase, lisible dès la première image
  scene($('#sa'),t,0,2.5,0);
  lines('#a-h',t,-1);
  $('#a-h').style.transform=`scale(${1+.035*E.inOut(P(t,0,2.5))})`;
  const gap=34, off=(t*95)%gap;
  A.forEach((c,i)=>{const d=i*gap+off; if(d>LA){c.setAttribute('r',0);return} const p=pathA.getPointAtLength(d); c.setAttribute('cx',p.x);c.setAttribute('cy',p.y);c.setAttribute('r',10)});
  pop($('#a-stamp'),t,.32,.55,2.3,-34,-10);
  const hit=P(t,.42,.18); const sh=hit>0&&hit<1?Math.sin(hit*Math.PI*5)*(1-hit)*9:0; $('#a-h').style.translate=`${sh}px ${-sh*.6}px`;
  // B — le parcours
  scene($('#sb'),t,2.5,6.45);
  { const z=E.inOut(P(t,4.15,.95)), fy=1560+(1170-1560)*E.inOut(P(t,2.75,1.35));
    const S=1.3+(1-1.3)*z, fx=610+(540-610)*z, FY=fy+(960-fy)*z;
    $('#b-cam').style.transform=`translate(${540-fx*S}px,${960-FY*S}px) scale(${S})`; }
  const run=E.inOut(P(t,2.75,1.35)), L1=pb1.getTotalLength();
  B0.forEach(c=>c.setAttribute('r',t>=2.5?9:0));
  B1.forEach((c,i)=>c.setAttribute('r', i*30<=run*L1?9:0));
  const rp=pb1.getPointAtLength(run*L1); $('#b-run').setAttribute('cx',rp.x); $('#b-run').setAttribute('cy',rp.y); $('#b-run').style.opacity=t<4.25?1:Math.max(0,1-(t-4.25)*6);
  const fut=P(t,4.3,.9); B2.forEach((c,i)=>{ c.setAttribute('r', i/B2.length<fut?6.5:0); c.style.opacity=.38 });
  pop($('#cp0'),t,2.6,.4,.2); fade($('#l0'),t,2.62,.4,40);
  pop($('#cp1'),t,4.05,.5,.3); fade($('#l1'),t,4.0,.4,40);
  const br=P(t,4.1,.7); $('#cp1b').style.opacity=br>0&&br<1?1-br:0; $('#cp1b').style.transform=`translate(-50%,-50%) scale(${1+br*1.6})`;
  $('#mark').style.transform=`scaleX(${E.outExpo(P(t,4.45,.45))})`;
  pop($('#cp2'),t,4.6,.4,.2); fade($('#l2'),t,4.6,.4,40);
  const pl=1+.12*Math.max(0,Math.sin((t-4.9)*7)); if(t>5) $('#cp2').style.transform=`translate(-50%,-50%) scale(${pl})`;
  pop($('#cp3'),t,5.0,.45,.2); fade($('#l3'),t,5.0,.4,40);
  // C — deux dossards
  scene($('#sc'),t,6.45,9.75);
  lines('#c-h',t,6.55,.12);
  pop($('#bib2'),t,7.05,.6,.6,-22,-6,620); pop($('#bib3'),t,7.25,.6,.6,20,5,620);
  fade($('#c-f'),t,7.9,.4,24);
  // D — quelques heures par mois
  scene($('#sd'),t,9.75,12.05);
  lines('#d-h',t,9.85,.1); lines('#d-f',t,10.25); fade($('#d-c'),t,10.6,.4,30);
  // E — signature
  scene($('#se'),t,12.05,13.6);
  pop($('#e-logo'),t,12.15,.55,.3); lines('#e-n',t,12.35); lines('#e-t',t,12.5); fade($('#e-u'),t,12.7,.4,20);
}
"""
open(str(HERE / 'build' / 'v1.html'), 'w').write(page(body, script))
print('ok')
