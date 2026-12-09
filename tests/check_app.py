"""Local Chromium DOM smoke test; run with Python Playwright and Chromium installed.
Uses document injection so no external network or app hosting is required."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json
ROOT=Path(__file__).resolve().parents[1]
HTML=(ROOT/'index.html').read_text()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844})
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.route('**/*',lambda r:r.abort())
    # Simulated persisted data for migration and reload. Actual IndexedDB is unavailable on about:blank.
    seed={'week':5,'day':0,'sets':{'w4d0':{'0':4},'w5d0':{'1':2}},'done':['w4d0'],'doneDates':[{'id':'w4d0','d':'2026-01-01'}], 'xp':321,'name':'Test','onboarded':1,'awarded':{'w5d0-1':2},'boost':2,'progVer':2}
    storage=f'<script>const mem=new Map([["hourglass-coach-v1",JSON.stringify({json.dumps(seed)})]]);Object.defineProperty(window,"localStorage",{{value:{{getItem:k=>mem.get(k)||null,setItem:(k,v)=>mem.set(k,v),removeItem:k=>mem.delete(k)}}}});</script>'
    page.set_content(HTML.replace('</head><body>','</head><body>'+storage,1),wait_until='domcontentloaded')
    page.wait_for_function('booted');page.evaluate('Q.length=0;ovOpen=false;$("#ov").hidden=true;S.doneDates=[]; S.sound=false; S.week=5; S.day=0; renderToday();')
    assert page.evaluate('S.xp>=321 && S.done.includes("w4d0") && S.legacyTraining.sets.w5d0[1]===2 && S.boost===0')
    print('PASS legacy migration: history, XP, archived partial sets')
    assert page.evaluate('[1,14,27,40,52].every(w=>[0,2].reduce((n,d)=>n+sessionPlan(`w${w}d${d}`).reduce((a,e)=>a+e.sets[0],0),0)===14)')
    page.evaluate('hg().level="gentle";renderToday()');assert '10 planned' in page.locator('#adaptiveCoach').inner_text()
    page.evaluate('hg().level="standard";hg().readiness[sid()]={sleep:true,sore:true};renderToday()');assert page.evaluate('sessionPlan().reduce((a,e)=>a+e.sets[0],0)===4')
    page.evaluate('delete hg().readiness[sid()];renderToday();openPlayer()')
    assert page.locator('#exList .ex.cur h3').inner_text()=='Hip Thrust'
    card=page.locator('#exList .ex.cur')
    # Verify actual UI prevents missing data, then log 3 real sets.
    card.locator('.set').nth(0).dispatch_event("click");assert page.evaluate('!S.sets[sid()]')
    for j in range(3):
        card.locator('[data-load]').fill('30 lb total');card.locator('[data-reps]').fill('12');card.locator('[data-rir]').select_option('2');card.locator('[data-form]').select_option('good');card.locator('.set').nth(j).dispatch_event("click")
    assert page.evaluate('hg().records[sid()][0].sets.length===3 && S.sets[sid()][0]===3 && tLeft>0')
    card.locator('.set').nth(2).dispatch_event("click");assert page.evaluate('hg().records[sid()][0].sets.length===2 && S.sets[sid()][0]===2')
    card.locator('[data-load]').fill('30 lb total');card.locator('[data-reps]').fill('12');card.locator('[data-rir]').select_option('2');card.locator('[data-form]').select_option('good');card.locator('.set').nth(2).dispatch_event("click")
    page.evaluate('closePlayer(); S.done.push(sid());S.doneDates.push({id:sid(),d:today()});S.week=6;S.day=0;renderToday()')
    assert 'increase' in page.evaluate('adviceFor(sessionPlan()[0])') or 'increment' in page.evaluate('adviceFor(sessionPlan()[0])')
    assert page.evaluate('gluteSpacing()')
    print('PASS set validation, logging, undo, rest timer, progression and spacing')
    page.evaluate('hg().records.w5d0[0].sets.forEach(x=>x.cap=true); S.doneDates=[]; hg().records.w5d0[0].date="2026-01-01";renderToday()')
    assert page.evaluate('sessionPlan()[0].hi===15')
    page.evaluate('S.day=2;S.knee=true;renderToday()');assert page.evaluate('sessionPlan()[0].id==="slrdl"')
    page.evaluate('S.knee=false;renderToday()');assert page.evaluate('sessionPlan()[0].id==="split"')
    page.evaluate('openPlayer(); showEx(0)');page.locator('#exList .ex.cur [data-painskip]').dispatch_event("click");assert page.evaluate('wasSkipped(0)&&hg().records[sid()][0].pain')
    page.evaluate('closePlayer();renderToday()');assert page.locator('#hgRest').is_enabled()
    page.on('dialog',lambda d:d.accept());page.locator('#hgRest').dispatch_event("click");assert page.evaluate('!!hg().rested.w6d2')
    print('PASS equipment limit, knee substitution, pain stop, recovery')
    # Full 52-week calendar, optional day not needed. Actual workout counts remain untouched.
    page.evaluate('S.done=[];hg().rested={};S.week=1;S.day=0;for(let w=1;w<=52;w++){for(let d=0;d<3;d++)S.done.push(`w${w}d${d}`);advanceAdaptive();}renderToday();renderPlan()')
    assert page.evaluate('S.week===52 && S.done.length===156 && levelOf().L===19')
    page.evaluate('renderProgress()');assert page.locator('#strengthProgress').inner_text()
    assert page.evaluate('husbandSnap(true).lg.length===0 && husbandSnap(true).strength.length>0')
    # V62: independent beginner arm program, equipment and optional treadmill.
    page.evaluate('S.week=7;S.day=1;S.done=[];S.doneDates=[];hg().plans={};hg().records={};hg().level="standard";delete hg().upperLevel;renderToday()')
    assert page.locator('#hgUpper').input_value()=='beginner'
    assert page.evaluate('sessionPlan().find(e=>e.id==="curl").hi===10 && sessionPlan().find(e=>e.id==="row").sets[0]===2 && sessionPlan().some(e=>e.id==="triceps")')
    assert page.evaluate('sessionPlan().find(e=>e.id==="curl").sv[0].includes("2–5 lb")')
    assert page.evaluate('sessionPlan("w7d0").reduce((n,e)=>n+e.sets[0],0)===7')
    page.locator('#hgUpper').select_option('standard')
    assert page.evaluate('sessionPlan().find(e=>e.id==="row").sets[0]===3')
    page.locator('#hgUpper').select_option('beginner')
    page.locator('#hgWalkMins').evaluate('(e)=>e.closest("details").open=true')
    page.locator('#hgWalkMins').fill('12');page.locator('#hgWalkLog').dispatch_event('click')
    assert page.evaluate('hg().walks.slice(-1)[0].minutes===12 && S.done.length===0 && !hg().records[sid()]')
    page.locator('#hgWalkUndo').dispatch_event('click');assert page.evaluate('hg().walks.length===0')
    # V61 locked plan retains its original indices and set counts after update.
    page.evaluate('hg().plans[sid()]=sessionPlan().filter(e=>e.id!=="triceps");hg().plans[sid()][3].sv=["Old guidance"];renderToday()')
    assert page.evaluate('sessionPlan().length===5 && sessionPlan()[3].id==="curl" && sessionPlan()[3].sv[0].includes("10 lb")')
    print('PASS beginner arms, independent glute volume, equipment, optional treadmill log/undo and locked-plan compatibility')
    assert not errors,errors
    print('PASS 52-week simulation, rewards, progress, husband snapshot, no page errors')
    print('All checks passed.')
    b.close()
