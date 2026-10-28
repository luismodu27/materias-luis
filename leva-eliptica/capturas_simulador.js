const { chromium } = require('playwright');
(async () => {
  const proxy = process.env.HTTPS_PROXY ? { server: process.env.HTTPS_PROXY } : undefined;
  const browser = await chromium.launch({ proxy, args:['--ignore-certificate-errors','--disable-background-timer-throttling','--disable-renderer-backgrounding','--disable-backgrounding-occluded-windows'] });
  const cases = JSON.parse(process.argv[2]);
  await Promise.all(cases.map(async c => {
    const page = await browser.newPage({ viewport: { width: 1100, height: 900 }, deviceScaleFactor: 3, ignoreHTTPSErrors: true });
    await page.goto('https://mm2-nitk.vlabs.ac.in/exp/elliptical-cam-mechanism/simulation/index.html', { waitUntil: 'load', timeout: 60000 });
    await page.waitForTimeout(3000);
    await page.evaluate(([a,b,w]) => {
      $("#aspinner").spinner("value", a); $("#bspinner").spinner("value", b); $("#omegaspinner").spinner("value", w);
      const cv = document.getElementById("simscreen");
      const W = cv.width, H = cv.height;
      cv.style.width = W + "px"; cv.style.height = H + "px";
      cv.width = W * 3; cv.height = H * 3;
      cv.getContext("2d").setTransform(3, 0, 0, 3, 0, 0);
      varupdate(); enableGraphDraw();
      ptx=[];pty=[];ptxdot=[];ptxddot=[];ptxdddot=[];j=20;accel=[0];jerkk=[0];
    }, [c.a, c.b, c.w]);
    const t0 = Date.now();
    await page.waitForFunction(n => pty.length >= n, c.pts, { timeout: 400000, polling: 1000 });
    const el = await page.$('#simscreen');
    await el.screenshot({ path: 'hr_' + c.name + '.png' });
    console.log('saved', c.name, (Date.now()-t0)/1000, 's');
    await page.close();
  }));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
