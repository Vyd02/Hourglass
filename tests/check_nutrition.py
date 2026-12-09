from pathlib import Path
from playwright.sync_api import sync_playwright
import json
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/'index.html').read_text()
seed={'week':5,'day':0,'done':['w4d0'],'xp':321,'onboarded':1,'fuel':{'w':150,'h':64,'a':25,'act':'1.55','bf':True,'g':'build'},'fuelOut':{'kcal':2800,'p':120},'tank':{'d':'2026-12-09','p':45,'w':24}}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']);page=b.new_page(viewport={'width':390,'height':844});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.route('**/*',lambda r:r.abort());page.on('dialog',lambda d:d.accept())
 storage=f'<script>const mem=new Map([["hourglass-coach-v1",JSON.stringify({json.dumps(seed)})]]);Object.defineProperty(window,"localStorage",{{value:{{getItem:k=>mem.get(k)||null,setItem:(k,v)=>mem.set(k,v),removeItem:k=>mem.delete(k)}}}});</script>'
 page.set_content(html.replace('</head><body>','</head><body>'+storage,1),wait_until='domcontentloaded');page.wait_for_function('booted')
 assert page.evaluate('S.fuel.bfExtra===450 && S.fuelOut.kcal>=2800 && S.done.includes("w4d0") && S.xp>=321')
 page.evaluate('''()=>{$('#fAct').value='1.375';$('#fWeight').value=130;calcFuel(true)}''');assert page.evaluate('S.fuelOut.kcal>=2800')
 page.evaluate('''()=>{$('#fManualKcal').value='2900';$('#fManualP').value='150';$('#fuelApply').click()}''');assert page.evaluate('S.fuelOut.kcal===2900&&S.pTarget===150')
 page.evaluate('''()=>{$('#fWeight').value=140;calcFuel(true);loadFuelInputs();calcFuel()}''');assert page.evaluate('S.fuelOut.kcal===2900&&S.fuelOut.p===150&&JSON.parse(localStorage.getItem(KEY)).fuel.manualKcal===2900')
 page.evaluate('''()=>{$('#fManualKcal').value='1500';$('#fuelApply').click()}''');assert page.evaluate('S.fuelOut.kcal===2900 && $("#fuelStatus").textContent.includes("1800")')
 page.evaluate('''()=>{hg().share=true;window.fuelSnap=husbandSnap(true);hg().share=false}''');assert page.evaluate('fuelSnap.fu.kcal===2900 && fuelSnap.fu.p===150 && fuelSnap.fu.manualKcal && !husbandSnap(true).fu.kcal')
 page.evaluate('''()=>{$('#fuelAuto').click()}''');assert page.evaluate('S.fuel.manualKcal===null && S.fuel.manualP===null && S.fuelOut.kcal<2900')
 page.evaluate('''()=>{$('#fBFExtra').value=500;calcFuel(true);window.high=S.fuelOut.kcal;$('#fBFExtra').value=330;calcFuel(true)}''');assert page.evaluate('S.fuel.bfExtra===330&&S.fuelOut.kcal===high')
 page.evaluate('''()=>{$('#fBF').checked=false;calcFuel(true)}''');assert page.evaluate('S.fuel.bfProtected===null&&S.fuelOut.bfExtra===0')
 assert not errors,errors
 print('PASS nutrition: legacy target protection, 450 default, activity/weight changes, manual goals, persistence, low-target validation, opt-in husband snapshot, explicit recalculation, allowance adjustment, breastfeeding toggle; no JS errors.')
 b.close()
