// node render.js page.html outdir duration [fps] [only=t1,t2,...]
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const [, , src, out, dur, fpsArg, only] = process.argv; const fps = +(fpsArg || 30);
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  p.on('pageerror', e => console.error('PAGE ERROR', e.message));
  await p.goto('file://' + path.resolve(src)); await p.evaluate(() => window.__ready);
  const stage = await p.$('#stage');
  const times = only ? only.split(',').map(Number) : [...Array(Math.round(+dur * fps)).keys()].map(i => i / fps);
  let i = 0;
  for (const t of times) {
    await p.evaluate(t => render(t), t);
    const name = only ? `t${t.toFixed(2)}.jpg` : `f${String(i).padStart(4, '0')}.jpg`;
    await stage.screenshot({ path: path.join(out, name), type: 'jpeg', quality: 93 }); i++;
  }
  await b.close(); console.log('frames', times.length);
})();
