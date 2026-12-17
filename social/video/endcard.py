from common import topo, L, A
def endcard(sid='se'):
    return f"""
<div class="sc" id="{sid}" style="background:var(--forest)">
  {topo('#F6F1EA', .06, 'topo2')}
  <img class="abs e-logo" src="{A}logo-mark.png" style="left:540px;top:730px;width:300px">
  <div class="abs bc e-n" style="left:0;right:0;top:930px;text-align:center;font-size:92px;color:var(--cream);letter-spacing:.06em">{L('Trails of Impact')}</div>
  <div class="abs fr e-t" style="left:0;right:0;top:1040px;text-align:center;font-size:70px;color:var(--lat)">{L('Un chemin à la fois.')}</div>
  <div class="abs b e-u" style="left:0;right:0;top:1176px;text-align:center;font-size:42px;color:var(--cream);opacity:.8">trailsofimpact.org</div>
</div>"""
def endjs(sid, a, b):
    return f"""scene($('#{sid}'),t,{a},{b}); pop($('#{sid} .e-logo'),t,{a+.1},.55,.3); lines('#{sid} .e-n',t,{a+.3}); lines('#{sid} .e-t',t,{a+.45}); fade($('#{sid} .e-u'),t,{a+.65},.4,20);"""
