const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const pg=await b.newPage();
await pg.goto('file://'+require('path').resolve(__dirname,'../parts/test.html')+'');const disco=await pg.evaluate(()=>discoSvg('ic'));
for(const [name,size,pad] of [['icon-512',512,.16],['icon-192',192,.16],['icon-maskable-512',512,.26],['apple-touch-icon',180,.14]]){
 await pg.setViewportSize({width:size,height:size});
 await pg.setContent(`<html><head><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600&display=block" rel="stylesheet"></head><body style="margin:0;width:${size}px;height:${size}px;background:radial-gradient(circle at 30% 25%,#f6c3d1,#d9849b 70%);display:grid;place-items:center;overflow:hidden">
 <div style="width:${size*(1-2*pad)}px;height:${size*(1-2*pad)}px;position:relative;display:grid;place-items:center"><div style="width:72%;height:72%">${disco.replace('<svg','<svg width="100%" height="100%"')}</div>
 <div style="position:absolute;bottom:-2%;font:600 ${size*(1-2*pad)*.19}px 'Playfair Display',serif;color:#fff;letter-spacing:.01em;text-shadow:0 2px 6px rgba(122,72,88,.5)">Daylight</div></div></body></html>`);
 await pg.waitForTimeout(800);await pg.screenshot({path:require('path').resolve(__dirname,`../assets/icons/${name}.png`)});}
await b.close()})();
