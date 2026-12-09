from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']);page=b.new_page(viewport={'width':390,'height':844});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.route('**/*',lambda r:r.abort())
 page.set_content((ROOT/'index.html').read_text(),wait_until='domcontentloaded');page.wait_for_function('booted');page.evaluate('Q.length=0;ovOpen=false;$("#ov").hidden=true;S.sound=false;S.week=1;S.day=0;S.done=[];S.doneDates=[];S.sets={};hg().plans={};hg().records={};renderToday()')
 page.locator('[data-growth-variant=thrust]').evaluate('(e)=>e.closest("details").open=true');page.locator('[data-growth-variant=thrust]').select_option('bsthrust65');assert page.evaluate('sessionPlan()[0].id==="bsthrust65"')
 page.evaluate('openPlayer()');card=page.locator('#exList .ex.cur');card.locator('[data-load]').fill('15 lb');card.locator('[data-reps]').fill('12');card.locator('[data-rir]').select_option('4');card.locator('[data-form]').select_option('good');card.locator('.set').nth(0).dispatch_event('click');assert 'Next set:' in card.inner_text();assert page.evaluate('hg().records[sid()][0].id==="bsthrust65" && !!hg().plans[sid()]')
 assert page.evaluate('nextSetAdvice({...sessionPlan()[0],light:true},hg().records[sid()][0]).includes("no increase")')
 assert page.evaluate('nextSetAdvice(sessionPlan()[0],{pain:true,sets:[{reps:12}]}).includes("Stop")')
 assert page.evaluate('growthCheck(Object.values(hg().records[sid()])).easy===1')
 page.evaluate('hg().fullShare=true');assert page.evaluate('growthCheck(husbandSnap(true).detail.records).easy===1')
 assert page.evaluate('growthCheck([{glute:"max",light:true,sets:[{reps:12,rir:2,form:"good"}]}]).total===0')
 assert not errors,errors
 print('PASS V65: variant selection, set logging, immediate guidance, pain/recovery guards, quality counts and sharing, no page errors.')
 b.close()
