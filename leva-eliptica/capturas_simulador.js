const { chromium } = require('playwright');
(async () => {
  const proxy = process.env.HTTPS_PROXY ? { server: process.env.HTTPS_PROXY } : undefined;
  const browser = await chromium.launch({ proxy, args:['--ignore-certificate-errors'] });
  const page = await browser.newPage({ viewport: { width: 1100, height: 900 }, ignoreHTTPSErrors: true });
  await page.goto('https://mm2-nitk.vlabs.ac.in/exp/elliptical-cam-mechanism/simulation/index.html', { waitUntil: 'load', timeout: 60000 });
  await page.waitForTimeout(3000);
  const cases = JSON.parse(process.argv[2]);
  // turn on graph
  await page.evaluate(() => enableGraphDraw());
  for (const c of cases) {
    await page.evaluate(([a,b,w]) => {
      $("#aspinner").spinner("value", a); $("#bspinner").spinner("value", b); $("#omegaspinner").spinner("value", w);
      ptx=[];pty=[];ptxdot=[];ptxddot=[];ptxdddot=[];j=20;accel=[0];jerkk=[0];
    }, [c.a, c.b, c.w]);
    await page.waitForTimeout(c.ms || 30000);
    const el = await page.$('#simscreen');
    await el.screenshot({ path: c.name + '.png' });
    console.log('saved', c.name);
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
