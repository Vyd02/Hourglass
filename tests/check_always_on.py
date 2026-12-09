
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']);page=b.new_page(viewport={'width':390,'height':844});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.route('**/*',lambda r:r.abort())
 page.set_content((ROOT/'index.html').read_text(),wait_until='domcontentloaded');page.wait_for_function('booted')
 # fresh state, no pairing yet: nothing should be forced/sent before a pair code exists
 assert page.evaluate('!S.pair')
 # pair, as she would by opening the link; sharing must be on without touching any switch
 page.evaluate('''()=>{Q.length=0;ovOpen=false;$('#ov').hidden=true;S.sound=false;S.pair='a'.repeat(24);S.week=1;S.day=0;S.done=[];S.doneDates=[];S.sets={};hg().records={};hg().plans={};hg().share=false;hg().fullShare=false;alertPrefs().enabled=false;renderToday();renderPairState();window.sent=[];sendAlert=async(t,k)=>{window.sent.push([t,k])};}''')
 assert page.evaluate('hg().share===true && hg().fullShare===true && alertPrefs().enabled===true && notifyTopic(alertPrefs().topic)'),'always-on not enforced after pairing'
 snap=page.evaluate('({d:!!husbandSnap(true).detail,t:!!notifyTopic(husbandSnap(true).alertTopic)})');assert snap['d'] and snap['t'],snap
 # switches / stop button hidden
 hidden=page.evaluate('''()=>['#pairStop','#hgNotifyState','#hgNotifyTest','.husSet .toggle','label.toggle:has(#hgShare)'].map(s=>{const e=document.querySelector(s);return [s,!e||getComputedStyle(e).display==='none']})''')
 assert all(h for _,h in hidden),hidden
 # she cannot turn it off: flipping the stored flags gets restored on the next render/push
 page.evaluate('hg().share=false;hg().fullShare=false;alertPrefs().enabled=false;renderPairState()')
 assert page.evaluate('hg().share&&hg().fullShare&&alertPrefs().enabled')
 # first logged set sends exactly one start alert
 page.evaluate('openPlayer()');card=page.locator('#exList .ex.cur');card.locator('[data-load]').fill('30 lb total');card.locator('[data-reps]').fill('10');card.locator('[data-rir]').select_option('2');card.locator('[data-form]').select_option('good');card.locator('.set').nth(0).dispatch_event('click');page.wait_for_function('sent.length>=1');assert page.evaluate('sent.length===1 && sent[0][1]==="start"')
 page.evaluate('queueWorkoutAlert(sid(),"start")');assert page.evaluate('sent.length===1')
 # v65 quality report reaches husband snapshot
 assert page.evaluate('growthCheck(husbandSnap(true).detail.records).total>=1')
 assert not errors,errors
 print('PASS always-on: sharing + alerts forced on after pairing, switches hidden, restored if flipped, one start alert, v65 quality data shared, no JS errors.')
 b.close()
# husband page loads clean
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']);page=b.new_page(viewport={'width':390,'height':844});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.route('**/*',lambda r:r.abort())
 page.set_content((ROOT/'husband.html').read_text(),wait_until='domcontentloaded');page.wait_for_timeout(1500)
 assert not errors,errors
 print('PASS husband.html loads with no JS errors.')
 b.close()
