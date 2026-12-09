from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']);page=b.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.route('**/*',lambda r:r.abort())
 page.set_content((ROOT/'index.html').read_text(),wait_until='domcontentloaded');page.wait_for_function('booted');page.evaluate('''()=>{Q.length=0;ovOpen=false;$('#ov').hidden=true;S.sound=false;S.pair='a'.repeat(24);S.week=1;S.day=0;S.done=[];S.doneDates=[];S.sets={};hg().records={};hg().plans={};hg().walks=[{date:today(),minutes:12}];hg().readiness={w1d0:{sleep:true}};renderToday();renderPairState();window.sent=[];window.failPush=false;sendAlert=async(t,k)=>{if(window.failPush)throw Error('offline');window.sent.push([t,k])};}''')
 assert page.evaluate('!husbandSnap(true).detail && !husbandSnap(true).alertTopic')
 page.locator('#hgFullShare').dispatch_event('click');page.locator('#hgNotify').dispatch_event('click')
 # use change explicitly in headless UI, hidden settings controls
 page.evaluate('''()=>{if(!hg().fullShare){$('#hgFullShare').checked=true;$('#hgFullShare').dispatchEvent(new Event('change'))}if(!alertPrefs().enabled){$('#hgNotify').checked=true;$('#hgNotify').dispatchEvent(new Event('change'))}openPlayer()}''')
 assert page.evaluate('notifyTopic(husbandSnap(true).alertTopic) && husbandSnap(true).detail.walks[0].minutes===12')
 assert page.evaluate('sent.length===0')
 card=page.locator('#exList .ex.cur');card.locator('[data-load]').fill('30 lb total');card.locator('[data-reps]').fill('10');card.locator('[data-rir]').select_option('2');card.locator('[data-form]').select_option('good');card.locator('.set').nth(0).dispatch_event('click');page.wait_for_function('sent.length===1');assert page.evaluate('sent[0][1]==="start" && husbandSnap(true).detail.records[0].sets[0].reps===10')
 page.evaluate('queueWorkoutAlert(sid(),"start")');assert page.evaluate('sent.length===1')
 # Finish path through actual button; seed remaining set counts to meet completion threshold.
 page.evaluate('activeEx().forEach(({e,i})=>S.sets[sid()][i]=setsFor(e,S.week));window.failPush=true;playerSync()');page.locator('#finishBtn').dispatch_event('click');page.wait_for_function('Object.values(alertPrefs().events).some(x=>x.kind==="finish"&&x.status==="pending")');page.evaluate('window.failPush=false');page.evaluate('flushWorkoutAlerts()');page.wait_for_function('sent.length===2');assert page.evaluate('sent[1][1]==="finish"')
 page.evaluate('''()=>{window.snapshot=husbandSnap(true);window.HUSBAND_ONLY=1;const s=husbandDetails(snapshot,(t,b)=>t+b);if(!s.includes('30 lb total')||!s.includes('12 min'))throw Error('missing details');window.HUSBAND_ONLY=0;}''')
 page.evaluate('''()=>{$('#hgNotify').checked=false;$('#hgNotify').dispatchEvent(new Event('change'));$('#hgFullShare').checked=false;$('#hgFullShare').dispatchEvent(new Event('change'));queueWorkoutAlert('w2d0','start')}''');assert page.evaluate('!husbandSnap(true).detail && !husbandSnap(true).alertTopic && sent.length===2')
 assert not errors,errors
 print('PASS: opt-in data and alert privacy; no alert from opening player; first-set start; duplicate suppression; actual finish path; offline retry; history display; opt-out; no JS errors. Push transport mocked, no live service contacted.')
 b.close()
