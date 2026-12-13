import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile,stat} from 'node:fs/promises';
import {resolve,extname,sep} from 'node:path';
import {chromium} from 'playwright';
const root=resolve('dist'),base='/awesome-local-first/';
const mime={'.html':'text/html; charset=utf-8','.js':'text/javascript','.css':'text/css','.json':'application/json','.webmanifest':'application/manifest+json','.png':'image/png','.svg':'image/svg+xml','.xml':'application/xml'};
const server=createServer(async(req,res)=>{
 try{
  const path=decodeURIComponent(new URL(req.url,'http://localhost').pathname);
  if(!path.startsWith(base)){res.writeHead(404).end();return}
  let file=resolve(root,path.slice(base.length));
  if(file!==root&&!file.startsWith(root+sep)){res.writeHead(403).end();return}
  if((await stat(file)).isDirectory())file=resolve(file,'index.html');
  const bytes=await readFile(file);res.writeHead(200,{'Content-Type':mime[extname(file)]||'application/octet-stream','Cache-Control':'no-cache'});res.end(bytes);
 }catch{res.writeHead(404).end()}
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
let browser;
try{
 browser=await chromium.launch({headless:true});
 const context=await browser.newContext({viewport:{width:390,height:844},acceptDownloads:true});
 const page=await context.newPage();const errors=[];page.on('pageerror',e=>errors.push(String(e)));
 const home='http://127.0.0.1:'+server.address().port+base;
 await page.goto(home);
 await page.waitForFunction(()=>navigator.serviceWorker.controller,{},{timeout:90000});
 const first=await page.locator('[data-entry]').first().getAttribute('data-entry');
 assert.ok(first);
 await page.locator('#search').fill(first);
 await page.locator('#search').fill('');
 const visible=await page.locator('[data-entry]:visible').count();
 assert.ok(visible>0);
 const downloadPromise=page.waitForEvent('download');await page.locator('#export-json').click();const download=await downloadPromise;
 const exported=JSON.parse(await readFile(await download.path(),'utf8'));assert.equal(exported.entries.length,visible);
 await page.locator('#view-toggle').click();assert.ok(await page.locator('#cards').evaluate(el=>el.classList.contains('compact')));
 await page.goto(home+'insights/');assert.ok(await page.locator('.bar-row').count()>0);
 await page.locator('.bar-row a').first().click();assert.ok(await page.locator('#category').inputValue());
 await page.goto(home+'collections/');await page.locator('#collection-name').fill('Browser smoke');await page.locator('#create-collection button').click();await page.locator('#collection-list h2').filter({hasText:'Browser smoke'}).waitFor();
 await context.setOffline(true);
 await page.goto(home);assert.ok(await page.locator('[data-entry]').count()>0);
 await page.goto(home+'projects/'+first+'/');assert.ok(await page.locator('h1').textContent());
 await page.goto(home+'compare/?ids='+first);await page.locator('#table-wrap').waitFor({state:'visible'});
 await page.goto(home+'collections/');await page.locator('#collection-list h2').filter({hasText:'Browser smoke'}).waitFor();
 assert.deepEqual(errors,[]);
 await context.close();console.log('Browser smoke passed: mobile, filtered export, insights, collections and offline routes');
}finally{if(browser)await browser.close();await new Promise(r=>server.close(r))}
