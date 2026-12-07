import os, json
R='/home/user/sheetpilot'
BASE='https://lukasdonner.github.io/sheetpilot/'
ETSY='https://www.etsy.com/listing/'
SHOP='https://www.etsy.com/shop/SheetPilotByLukas'
IMG={k:v for k,v in [
 ('calc','https://i.etsystatic.com/68988054/r/il/0ba699/8981086098/il_fullxfull.8981086098_qhuj.jpg'),
 ('prop','https://i.etsystatic.com/68988054/r/il/094789/8981085864/il_fullxfull.8981085864_f78v.jpg'),
 ('loss','https://i.etsystatic.com/68988054/r/il/eb2108/8981071100/il_fullxfull.8981071100_bzvm.jpg'),
 ('back','https://i.etsystatic.com/68988054/r/il/1f3ff2/9044675367/il_fullxfull.9044675367_6qve.jpg'),
 ('journal','https://i.etsystatic.com/68988054/r/il/63aeed/8981085646/il_fullxfull.8981085646_n63r.jpg'),
 ('plan','https://i.etsystatic.com/68988054/r/il/1194ba/8996857538/il_fullxfull.8996857538_6pya.jpg'),
 ('crypto','https://i.etsystatic.com/68988054/r/il/90c1c8/8996859596/il_fullxfull.8996859596_7xlb.jpg'),
]}
PROD={
 'calc':('4630481673','Position Size Calculator Spreadsheet','Every instrument, prop firm rules check. Google Sheets + Excel.'),
 'prop':('4619393944','Prop Firm Tracker Spreadsheet','Up to 12 accounts, daily loss + trailing drawdown, payouts.'),
 'loss':('4629731772','Daily Loss Guard for TradingView','Shows your exact loss-limit price on the chart.'),
 'back':('4634317867','Backtesting Spreadsheet Pro','Expectancy, edge verdict, target optimizer, risk simulator.'),
 'journal':('4612143477','Trading Journal Spreadsheet','Dashboard, P&L calendar, mistakes that cost you money.'),
 'plan':('4634321902','Trading Plan Template','Filled-in example, rules, risk limits, cheat sheet.'),
 'crypto':('4634317967','Crypto Trading Journal','P&L calendar + HODL portfolio tracker.'),
}
CSS=r'''
:root{--bg:#131722;--panel:#1e222d;--line:#2a2e39;--ink:#d1d4dc;--mut:#9598a1;--wh:#fff;--grn:#089981;--red:#f23645;--blue:#2962ff}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Inter,sans-serif}
a{color:#5b8cff}
.wrap{max-width:980px;margin:0 auto;padding:0 16px}
header{border-bottom:1px solid var(--line);background:#0f121a}
header .wrap{display:flex;align-items:center;justify-content:space-between;height:58px;gap:12px}
.logo{color:var(--wh);font-weight:800;text-decoration:none;letter-spacing:.3px;display:flex;align-items:center;gap:8px}
.logo i{display:inline-block;width:10px;height:22px;background:var(--grn);border-radius:2px;box-shadow:14px -6px 0 var(--grn),-14px 5px 0 var(--red);margin:0 16px}
nav a{color:var(--mut);text-decoration:none;margin-left:16px;font-size:14px}nav a:hover{color:var(--wh)}
@media(max-width:640px){nav .hide{display:none}}
h1{color:var(--wh);font-size:clamp(28px,5vw,40px);line-height:1.15;margin:36px 0 10px}
h2{color:var(--wh);font-size:22px;margin:36px 0 10px}
.lead{color:var(--mut);font-size:18px;margin:0 0 24px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:20px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:20px}@media(max-width:760px){.grid{grid-template-columns:1fr}}
label{display:block;font-size:13px;color:var(--mut);margin:12px 0 4px}
input,select{width:100%;background:#131722;border:1px solid var(--line);color:var(--wh);border-radius:8px;padding:10px 12px;font-size:16px}
input:focus,select:focus{outline:none;border-color:var(--blue)}
.row{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.out{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.stat{background:#131722;border:1px solid var(--line);border-radius:10px;padding:12px}
.stat b{display:block;color:var(--wh);font-size:24px;font-variant-numeric:tabular-nums}
.stat span{font-size:12px;color:var(--mut);text-transform:uppercase;letter-spacing:.5px}
.stat.big{grid-column:1/-1}.stat.big b{font-size:34px;color:var(--grn)}
.warn b{color:var(--red)!important}.ok b{color:var(--grn)!important}
.note{font-size:13px;color:var(--mut);margin-top:12px}
.tools{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}@media(max-width:640px){.tools{grid-template-columns:1fr}}
.tool{display:block;text-decoration:none;color:var(--ink)}.tool:hover{border-color:var(--blue)}
.tool h3{color:var(--wh);margin:0 0 6px;font-size:18px}
.prods{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}@media(max-width:760px){.prods{grid-template-columns:1fr 1fr}}@media(max-width:460px){.prods{grid-template-columns:1fr}}
.prod{text-decoration:none;color:var(--ink);padding:0;overflow:hidden}.prod img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block}
.prod div{padding:12px}.prod h4{color:var(--wh);margin:0 0 4px;font-size:15px}.prod p{margin:0;font-size:13px;color:var(--mut)}
.cta{display:inline-block;background:var(--grn);color:#fff;font-weight:700;text-decoration:none;padding:12px 18px;border-radius:8px;margin-top:8px}
.faq p{color:var(--mut)}
footer{border-top:1px solid var(--line);margin-top:56px;padding:24px 0;font-size:13px;color:var(--mut)}
'''
def prodcards(keys):
    out='<div class="prods">'
    for k in keys:
        lid,t,d=PROD[k]
        out+=f'<a class="card prod" href="{ETSY}{lid}" target="_blank" rel="noopener"><img loading="lazy" src="{IMG[k]}" alt="{t}"><div><h4>{t}</h4><p>{d}</p></div></a>'
    return out+'</div>'
def page(path,title,desc,h1,lead,body,script='',prods=('calc','prop','back')):
    depth=path.count('/')
    pre='../'*depth
    canon=BASE+path
    html=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{canon}">
<link rel="stylesheet" href="{pre}style.css"></head><body>
<header><div class="wrap"><a class="logo" href="{pre}"><i></i>SheetPilot</a><nav><a href="{pre}position-size-calculator/">Position size</a><a class="hide" href="{pre}prop-firm-daily-loss-calculator/">Daily loss</a><a class="hide" href="{pre}trailing-drawdown-calculator/">Drawdown</a><a href="{pre}risk-of-ruin-calculator/">Risk of ruin</a></nav></div></header>
<main class="wrap"><h1>{h1}</h1><p class="lead">{lead}</p>
{body}
<h2>Tools for traders who want to stop guessing</h2>
<p class="lead" style="font-size:16px">Free calculators are a start. These spreadsheets and TradingView indicators do it for every trade, automatically.</p>
{prodcards(prods)}
<p><a class="cta" href="{SHOP}" target="_blank" rel="noopener">See all SheetPilot tools on Etsy</a></p>
</main><footer><div class="wrap">SheetPilot by Lukas. Free trading calculators. Educational tools only, not financial advice. Check your prop firm's exact rules before trading.</div></footer>
{('<script>'+script+'</script>') if script else ''}</body></html>'''
    full=os.path.join(R,path,'index.html') if path else os.path.join(R,'index.html')
    os.makedirs(os.path.dirname(full),exist_ok=True); open(full,'w').write(html)

COMMON_JS=r'''
const $=id=>document.getElementById(id);const v=id=>parseFloat(String($(id).value).replace(',', '.'))||0;
const f=(x,d=2)=>isFinite(x)?x.toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d}):'–';
document.querySelectorAll('input,select').forEach(e=>e.addEventListener('input',calc));
'''
# ---------- Position size
inst=[('Stocks / ETFs (shares)','stock',0,0),('Forex standard lot (pips, USD quote)','fx',0.0001,10),('Forex JPY pairs (pips)','fxjpy',0.01,1000/150),
('ES S&P 500 E-mini','fut',0.25,12.5),('MES Micro S&P','fut',0.25,1.25),('NQ Nasdaq E-mini','fut',0.25,5),('MNQ Micro Nasdaq','fut',0.25,0.5),
('YM Dow E-mini','fut',1,5),('MYM Micro Dow','fut',1,0.5),('RTY Russell E-mini','fut',0.1,5),('M2K Micro Russell','fut',0.1,0.5),
('CL Crude Oil','fut',0.01,10),('MCL Micro Crude','fut',0.01,1),('GC Gold','fut',0.1,10),('MGC Micro Gold','fut',0.1,1),('6E Euro FX','fut',0.00005,6.25),
('Crypto (coins/units)','crypto',0,0)]
opts="".join(f"<option value=\"{i}\"{' selected' if i==6 else ''}>{n}</option>" for i,(n,*_ ) in enumerate(inst))
body=f'''<div class="grid"><div class="card">
<label>Instrument</label><select id="ins">{opts}</select>
<div class="row"><div><label>Account balance ($)</label><input id="bal" inputmode="decimal" value="50000"></div><div><label>Risk per trade (%)</label><input id="risk" inputmode="decimal" value="0.5"></div></div>
<div class="row"><div><label>Entry price</label><input id="en" inputmode="decimal" value="21500"></div><div><label>Stop loss price</label><input id="sl" inputmode="decimal" value="21480"></div></div>
<div class="row"><div><label>Take profit price (optional)</label><input id="tp" inputmode="decimal" value="21540"></div><div><label>Commission per contract/lot round trip ($)</label><input id="com" inputmode="decimal" value="0"></div></div>
</div><div class="card"><div class="out">
<div class="stat big"><span id="unitlbl">Position size</span><b id="size">–</b></div>
<div class="stat"><span>Money at risk</span><b id="mrisk">–</b></div><div class="stat"><span>Stop distance</span><b id="dist">–</b></div>
<div class="stat"><span>Actual risk %</span><b id="arisk">–</b></div><div class="stat"><span>Reward : risk</span><b id="rr">–</b></div>
<div class="stat"><span>Profit at target</span><b id="prof">–</b></div><div class="stat"><span>Risk per 1 unit</span><b id="per">–</b></div>
</div><p class="note" id="hint"></p></div></div>
<h2>How the position size is calculated</h2><div class="faq">
<p><b>Position size = (account × risk %) ÷ (stop distance × value per point)</b>. For futures the stop distance is counted in ticks and multiplied by the tick value of the contract (for example MNQ = $0.50 per 0.25 tick, NQ = $5.00). For forex, one pip on a standard lot is about $10 for USD-quoted pairs. Sizes are always rounded <b>down</b>, so you never risk more than you planned.</p>
<p><b>Why 0.25% to 1%?</b> With 1% risk, ten losses in a row cost about 9.6% of the account. With 3%, the same streak costs 26%. Prop firm daily loss limits are often 2% to 5%, so most funded traders risk 0.25% to 1% per trade.</p></div>'''
js=COMMON_JS+'const I='+json.dumps(inst)+r''';
function calc(){const [n,t,tick,tv]=I[$('ins').value];const bal=v('bal'),r=v('risk'),en=v('en'),sl=v('sl'),tp=v('tp'),com=v('com');
const money=bal*r/100,d=Math.abs(en-sl);let per,unit,sz,dist;
if(t=='stock'||t=='crypto'){per=d;unit=t=='stock'?'shares':'units';dist=f(d,t=='crypto'?4:2)+' per unit'}
else if(t=='fx'||t=='fxjpy'){const pips=d/tick;per=pips*tv;unit='lots';dist=f(pips,1)+' pips'}
else{const ticks=d/tick;per=ticks*tv;unit='contracts';dist=f(ticks,0)+' ticks ('+f(d,2)+' pts)'}
per+=com;
if(t=='fx'||t=='fxjpy'){sz=Math.floor(money/per*100)/100}else if(t=='crypto'){sz=Math.floor(money/per*10000)/10000}else{sz=Math.floor(money/per)}
const real=sz*per;$('unitlbl').textContent='Position size ('+unit+')';$('size').textContent=d>0?f(sz,(t=='fx'||t=='fxjpy')?2:t=='crypto'?4:0)+' '+unit:'–';
$('mrisk').textContent='$'+f(money);$('dist').textContent=d>0?dist:'–';$('arisk').textContent=d>0?f(real/bal*100)+'%':'–';
const rr=tp?Math.abs(tp-en)/d:0;$('rr').textContent=tp&&d?f(rr)+' R':'–';$('prof').textContent=tp&&d?'$'+f(real*rr):'–';$('per').textContent=d?'$'+f(per):'–';
$('hint').textContent=sz<1&&t=='fut'?'Your stop is too wide for this risk: even 1 contract risks more than planned. Use the micro contract or a tighter stop.':'Rounded down so you never risk more than planned.'}
calc();'''
page('position-size-calculator/','Position Size Calculator for Futures, Forex and Stocks | SheetPilot',
 'Free position size calculator for stocks, forex lots and futures contracts (ES, MES, NQ, MNQ, CL, GC). Enter account, risk % and stop to get exact size.',
 'Position Size Calculator','Exact shares, lots or contracts for your risk. Stocks, forex, crypto and futures including micros (MES, MNQ, MGC, MCL).',body,js,('calc','prop','journal'))
# ---------- Daily loss
body='''<div class="grid"><div class="card">
<div class="row"><div><label>Account size ($)</label><input id="acc" inputmode="decimal" value="100000"></div><div><label>Daily loss limit</label><input id="lim" inputmode="decimal" value="5"></div></div>
<label>Limit is in</label><select id="unit"><option value="pct">% of account size</option><option value="usd">dollars</option></select>
<label>Daily limit is measured from</label><select id="base"><option value="start">Start-of-day balance</option><option value="init">Initial account size</option><option value="eq">Start-of-day equity (incl. open trades)</option></select>
<div class="row"><div><label>Start-of-day balance ($)</label><input id="sod" inputmode="decimal" value="101200"></div><div><label>Closed P&amp;L today ($)</label><input id="pnl" inputmode="decimal" value="-1300"></div></div>
<div class="row"><div><label>Open risk to stop ($)</label><input id="open" inputmode="decimal" value="400"></div><div><label>Safety buffer (%)</label><input id="buf" inputmode="decimal" value="20"></div></div>
</div><div class="card"><div class="out">
<div class="stat big" id="leftbox"><span>You can still lose today</span><b id="left">–</b></div>
<div class="stat"><span>Daily limit</span><b id="limusd">–</b></div><div class="stat"><span>Breach balance</span><b id="floor">–</b></div>
<div class="stat"><span>Used so far</span><b id="used">–</b></div><div class="stat"><span>Left with buffer</span><b id="safe">–</b></div>
<div class="stat"><span>If stop hits, used</span><b id="ifstop">–</b></div><div class="stat"><span>Status</span><b id="st">–</b></div>
</div><p class="note">Buffer keeps you away from the hard limit (slippage, commissions, spread widening).</p></div></div>
<h2>How prop firm daily loss limits work</h2><div class="faq">
<p>Most prop firms set a <b>daily loss limit</b> of 2% to 5%. The key detail is what it is measured from. Many forex firms use the <b>start-of-day balance</b> or equity at server midnight, so yesterday's profit raises today's floor. Some futures firms use a fixed dollar amount from the start-of-day balance. Open (unrealized) losses usually count.</p>
<p>The safest habit: before every trade, check that <b>closed loss today + risk of the new trade</b> stays below your limit minus a buffer. That is exactly what the Daily Loss Guard indicator draws on your TradingView chart.</p></div>'''
js=COMMON_JS+r'''function calc(){const acc=v('acc'),lim=v('lim'),sod=v('sod'),pnl=v('pnl'),open=v('open'),buf=v('buf');
const limusd=$('unit').value=='pct'?acc*lim/100:lim;const b=$('base').value;const ref=b=='init'?acc:sod;const floor=ref-limusd;
const now=sod+pnl;const left=now-floor;const used=-pnl;const safe=left-limusd*buf/100;const after=left-open;
$('limusd').textContent='$'+f(limusd,0);$('floor').textContent='$'+f(floor,0);$('used').textContent='$'+f(Math.max(0,used),0)+' ('+f(Math.max(0,used)/limusd*100,0)+'%)';
$('left').textContent='$'+f(Math.max(0,left),0);$('safe').textContent='$'+f(Math.max(0,safe),0);$('ifstop').textContent=f((limusd-after)/limusd*100,0)+'%';
let s='OK',c='ok';if(left<=0){s='BREACHED';c='warn'}else if(after<=0){s='Trade would breach';c='warn'}else if(safe-open<=0){s='Inside buffer';c='warn'}
$('st').textContent=s;$('st').parentNode.className='stat '+c;$('leftbox').className='stat big '+(left<=limusd*0.3?'warn':'')}
calc();'''
page('prop-firm-daily-loss-calculator/','Prop Firm Daily Loss Limit Calculator (FTMO style, futures) | SheetPilot',
 'Free daily loss limit calculator for prop firm challenges. See how much you can still lose today, your breach balance, and whether your next trade fits.',
 'Prop Firm Daily Loss Calculator','How much can you still lose today before you break the rule? Includes open trade risk and a safety buffer.',body,js,('loss','prop','calc'))
# ---------- Trailing drawdown
body='''<div class="grid"><div class="card">
<div class="row"><div><label>Starting balance ($)</label><input id="start" inputmode="decimal" value="50000"></div><div><label>Max drawdown ($)</label><input id="dd" inputmode="decimal" value="2500"></div></div>
<label>Drawdown type</label><select id="type"><option value="eod">Trailing end-of-day (EOD)</option><option value="intra">Trailing intraday (from highest equity)</option><option value="static">Static (never moves)</option></select>
<div class="row"><div><label>Highest balance / equity so far ($)</label><input id="high" inputmode="decimal" value="51800"></div><div><label>Current balance ($)</label><input id="cur" inputmode="decimal" value="50900"></div></div>
<label>Drawdown stops trailing at (lock level)</label><select id="lock"><option value="start">Starting balance (most common)</option><option value="start100">Starting balance + $100</option><option value="none">Never locks</option></select>
</div><div class="card"><div class="out">
<div class="stat big" id="roombox"><span>Room left before failing</span><b id="room">–</b></div>
<div class="stat"><span>Failure level</span><b id="lvl">–</b></div><div class="stat"><span>Locked?</span><b id="locked">–</b></div>
<div class="stat"><span>Profit needed to lock</span><b id="tolock">–</b></div><div class="stat"><span>Room used</span><b id="usedp">–</b></div>
</div><p class="note">EOD trailing updates only on the closing balance. Intraday trailing follows your highest open equity, including unrealized profit you gave back.</p></div></div>
<h2>Trailing drawdown explained</h2><div class="faq">
<p>With a <b>trailing drawdown</b>, your failure level moves up as your account makes new highs. On a $50,000 account with $2,500 trailing drawdown, the floor starts at $47,500. If you close a day at $51,000, the floor becomes $48,500. Most futures prop firms stop trailing once the floor reaches the starting balance, so after +$2,500 the floor locks at $50,000.</p>
<p>The trap: intraday trailing counts unrealized profit. A trade that runs +$800 and comes back to breakeven has moved your floor up by $800. Track it per account in the Prop Firm Tracker spreadsheet.</p></div>'''
js=COMMON_JS+r'''function calc(){const st=v('start'),dd=v('dd'),hi=Math.max(v('high'),st),cur=v('cur'),t=$('type').value,lk=$('lock').value;
let lvl;if(t=='static')lvl=st-dd;else{lvl=hi-dd;const cap=lk=='start'?st:lk=='start100'?st+100:Infinity;lvl=Math.min(lvl,cap)}
const locked=t!='static'&&lk!='none'&&lvl>=(lk=='start'?st:st+100);const room=cur-lvl;
$('lvl').textContent='$'+f(lvl,0);$('room').textContent='$'+f(Math.max(0,room),0);$('locked').textContent=t=='static'?'Static':locked?'Yes':'No';
const need=(lk=='none'||t=='static')?null:(lk=='start'?st:st+100)+dd-hi;$('tolock').textContent=need==null?'–':need<=0?'Locked':'$'+f(need,0);
$('usedp').textContent=f(Math.min(100,Math.max(0,(dd-room)/dd*100)),0)+'%';$('roombox').className='stat big '+(room<dd*0.3?'warn':'')}
calc();'''
page('trailing-drawdown-calculator/','Trailing Drawdown Calculator for Prop Firms (EOD and Intraday) | SheetPilot',
 'Free trailing drawdown calculator for funded futures accounts. See your failure level, room left and how much profit locks the drawdown.',
 'Trailing Drawdown Calculator','Where is your failure level right now? EOD, intraday and static drawdown, with lock level.',body,js,('prop','loss','journal'))
# ---------- Risk of ruin
body='''<div class="grid"><div class="card">
<div class="row"><div><label>Win rate (%)</label><input id="wr" inputmode="decimal" value="45"></div><div><label>Average win (R)</label><input id="aw" inputmode="decimal" value="1.8"></div></div>
<div class="row"><div><label>Risk per trade (%)</label><input id="rk" inputmode="decimal" value="1"></div><div><label>Number of trades</label><input id="n" inputmode="decimal" value="100"></div></div>
<label>"Ruin" means a drawdown of (%)</label><input id="ruin" inputmode="decimal" value="10">
</div><div class="card"><div class="out">
<div class="stat big" id="exbox"><span>Expectancy per trade</span><b id="ex">–</b></div>
<div class="stat"><span>Chance to hit ruin</span><b id="por">–</b></div><div class="stat"><span>Median max drawdown</span><b id="mdd">–</b></div>
<div class="stat"><span>Likely longest losing streak</span><b id="ls">–</b></div><div class="stat"><span>Median return</span><b id="ret">–</b></div>
<div class="stat"><span>Break-even win rate</span><b id="be">–</b></div><div class="stat"><span>Profit factor</span><b id="pf">–</b></div>
</div><p class="note">Based on 4,000 simulated trade sequences (Monte Carlo). Results change slightly on each run.</p></div></div>
<h2>What risk of ruin means</h2><div class="faq">
<p><b>Risk of ruin</b> is the chance that a normal losing streak takes your account down to a level you cannot accept, for example the 10% max drawdown of a prop firm challenge. It depends on three things: win rate, average win in R, and how much you risk per trade.</p>
<p>A strategy with positive expectancy can still fail a challenge if the risk per trade is too high. Try 2% risk above, then 0.5%. Test your real numbers from your own trades with the Backtesting Spreadsheet.</p></div>'''
js=COMMON_JS+r'''function calc(){const p=v('wr')/100,w=v('aw'),r=v('rk')/100,n=Math.min(2000,Math.max(1,Math.round(v('n')))),ruin=v('ruin')/100;
const ex=p*w-(1-p);$('ex').textContent=(ex>=0?'+':'')+f(ex)+' R';$('exbox').className='stat big '+(ex<0?'warn':'');
$('be').textContent=f(100/(1+w),1)+'%';$('pf').textContent=p<1?f(p*w/(1-p)):'∞';
const S=4000;let ru=0,dds=[],rets=[],lss=[];for(let s=0;s<S;s++){let eq=1,pk=1,mdd=0,hit=false,st=0,mx=0;for(let i=0;i<n;i++){if(Math.random()<p){eq*=1+r*w;st=0}else{eq*=1-r;st++;if(st>mx)mx=st}
if(eq>pk)pk=eq;const dd=1-eq/pk;if(dd>mdd)mdd=dd;if(!hit&&1-eq/1>=ruin)hit=true}if(hit)ru++;dds.push(mdd);rets.push(eq-1);lss.push(mx)}
const med=a=>{a.sort((x,y)=>x-y);return a[a.length>>1]};$('por').textContent=f(ru/S*100,1)+'%';$('por').parentNode.className='stat '+(ru/S>0.2?'warn':'ok');
$('mdd').textContent=f(med(dds)*100,1)+'%';$('ret').textContent=f(med(rets)*100,1)+'%';$('ls').textContent=med(lss)+' trades'}
calc();'''
page('risk-of-ruin-calculator/','Risk of Ruin Calculator for Traders (Monte Carlo) | SheetPilot',
 'Free risk of ruin and drawdown calculator. Enter win rate, average win in R and risk per trade to see expectancy, losing streaks and chance of blowing a prop challenge.',
 'Risk of Ruin Calculator','Can your strategy survive a normal losing streak? Expectancy, drawdown and chance of failing, from 4,000 simulated runs.',body,js,('back','plan','journal'))
# ---------- index
body='''<div class="tools">
<a class="card tool" href="position-size-calculator/"><h3>Position size calculator</h3><p>Shares, forex lots or futures contracts (incl. MES, MNQ) for an exact risk %.</p></a>
<a class="card tool" href="prop-firm-daily-loss-calculator/"><h3>Prop firm daily loss calculator</h3><p>How much you can still lose today, breach balance, and if your next trade fits.</p></a>
<a class="card tool" href="trailing-drawdown-calculator/"><h3>Trailing drawdown calculator</h3><p>EOD vs intraday trailing, failure level and profit needed to lock it.</p></a>
<a class="card tool" href="risk-of-ruin-calculator/"><h3>Risk of ruin calculator</h3><p>Expectancy, losing streaks and chance of blowing an account, Monte Carlo.</p></a>
</div>'''
page('','Free Trading Calculators: Position Size, Prop Firm Drawdown, Risk of Ruin | SheetPilot',
 'Free calculators for day traders and prop firm traders: position size, daily loss limit, trailing drawdown and risk of ruin. No sign-up.',
 'Free trading calculators','Position size, prop firm daily loss, trailing drawdown and risk of ruin. Free, no sign-up, works on your phone.',body,'',('back','prop','loss'))
open(R+'/style.css','w').write(CSS)
urls=['','position-size-calculator/','prop-firm-daily-loss-calculator/','trailing-drawdown-calculator/','risk-of-ruin-calculator/']
open(R+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{u}</loc></url>' for u in urls)+'</urlset>\n')
open(R+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
open(R+'/README.md','w').write('# SheetPilot free trading calculators\n\nStatic site on GitHub Pages: '+BASE+'\n')
print('built')
