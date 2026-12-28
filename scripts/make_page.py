#!/usr/bin/env python3
'''Usage: make_page.py data.json output.html  (scores the profiles, adds alerts and builds the page)'''
import json,sys,datetime,html,os,urllib.parse
if len(sys.argv)!=3: sys.exit(__doc__)
c=json.load(open(sys.argv[1],encoding='utf-8'))
TPL=r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<meta name="description" content="Small Instagram creators to invite.">
<meta name="claude:search" content="List of small, recently active Instagram creators shown as cards or a table, with a score, explained metrics, alerts and profile links. Search, sort and filter on desktop and phone.">
<link href="https://fonts.googleapis.com/css2?family=__F2__:wght@400;600&family=__F1__:wght@700&display=swap" rel="stylesheet">
<style>
:root{--accent:__ACCENT__;--on:#FFFFFF;--ink:__INK__;--paper:__PAPER__;--white:#FFFFFF;--bg:var(--paper);--card:var(--white);--tx:var(--ink);--mu:#625d55;--bd:#e6dfd1;--strong:var(--ink);--head:"__FONT1__",system-ui,sans-serif;--body:"__FONT2__",system-ui,sans-serif;--r:12px}
@media(prefers-color-scheme:dark){:root{--bg:var(--ink);--card:#23201c;--tx:var(--paper);--mu:#bdb5a6;--bd:#3d382f;--accent:#2E3F73;--strong:var(--paper)}}
*{box-sizing:border-box}html,body{overflow-x:clip}
body{margin:0;background:var(--bg);color:var(--tx);font:400 16px/1.5 var(--body)}
main{max-width:960px;margin:0 auto;padding:20px 16px 48px}
header{display:flex;align-items:center;gap:12px}.logo{width:44px;height:44px;flex:none;fill:var(--accent)}
h1,h2{text-wrap:balance}h1{font:700 24px/1.2 var(--head);margin:0;overflow-wrap:break-word;min-width:0}header p{margin:2px 0 0;color:var(--mu);font-size:14px}
.bar{position:sticky;top:0;z-index:2;background:var(--bg);padding:12px 0;display:flex;flex-wrap:wrap;gap:8px}
input,select,button,.btn{font:600 15px var(--body);min-height:44px;border-radius:var(--r);border:1px solid var(--bd);background:var(--card);color:var(--tx);padding:8px 12px}
button,select,summary{cursor:pointer}
button:active,summary:active,.btn:active{transform:translateY(1px)}
:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
#q{flex:1 1 180px;min-width:0;font-weight:400}#sort{flex:1 1 180px;min-width:0}
#fb[aria-expanded=true]{background:var(--accent);border-color:var(--accent);color:var(--on)}
#panel{background:var(--card);border:1px solid var(--bd);border-radius:var(--r);padding:16px;margin-bottom:12px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr));gap:12px}
#panel[hidden]{display:none}
label[hidden]{display:none}label{display:flex;flex-direction:column;gap:4px;font-size:14px;font-weight:600}
#chips{display:flex;flex-wrap:wrap;gap:8px}#chips button{background:var(--accent);border-color:var(--accent);color:var(--on)}
#n{color:var(--mu);font-size:14px;margin:8px 0 12px}
details summary{font-size:14px;font-weight:600;text-decoration:underline;min-height:44px;display:flex;align-items:center}
#how{margin:12px 0 0}#how p{margin:0 0 8px;font-size:15px;max-width:70ch}
ol{list-style:none;margin:0;padding:0;display:grid;gap:12px}
li{background:var(--card);border:1px solid var(--bd);border-radius:var(--r);padding:16px;display:grid;grid-template-columns:56px minmax(0,1fr) auto;gap:12px 16px;align-items:start}
.score{width:56px;height:56px;border-radius:var(--r);border:2px solid var(--bd);display:grid;place-items:center;font:700 22px var(--head);font-variant-numeric:tabular-nums}
.score.hi{background:var(--accent);border-color:var(--accent);color:var(--on)}.score.mid{border-color:var(--strong)}
h2{font:700 18px/1.3 var(--head);margin:0;overflow-wrap:anywhere}.who p{margin:2px 0 0;font-size:14px;color:var(--mu)}
.btn{background:var(--accent);border-color:var(--accent);color:var(--on);text-decoration:none;display:inline-flex;align-items:center;justify-content:center;white-space:nowrap}
dl{grid-column:1/-1;margin:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px 16px;border-top:1px solid var(--bd);padding-top:12px}
dt{font-size:13px;line-height:1.35;color:var(--mu)}dd{margin:2px 0 0;font-weight:600;font-variant-numeric:tabular-nums}
.alerts{grid-column:1/-1;display:grid;gap:8px}
.al{display:flex;gap:8px;align-items:center;border:1.5px solid var(--strong);border-radius:8px;padding:8px 12px;font-size:14px;font-weight:600}
.al svg{width:16px;height:16px;flex:none;fill:none;stroke:currentColor;stroke-width:2}
#view{display:flex;gap:8px;margin-bottom:8px}#view button[aria-pressed=true]{background:var(--accent);border-color:var(--accent);color:var(--on)}
#tw{overflow:auto;max-height:75vh;background:var(--card);border:1px solid var(--bd);border-radius:var(--r)}#tw[hidden],#b[hidden]{display:none}
table{border-collapse:collapse;width:100%;min-width:880px;font-size:14px}th,td{padding:8px 12px;border-bottom:1px solid var(--bd);text-align:right;vertical-align:top;font-variant-numeric:tabular-nums}
th{position:sticky;top:0;background:var(--card);vertical-align:bottom;z-index:1;font-size:13px}th button{border:0;background:none;padding:0;font:600 13px var(--body);text-align:inherit}
th:first-child,td:first-child{text-align:left;position:sticky;left:0;background:var(--card);min-width:180px;max-width:240px}th:first-child{z-index:2}
td a{color:var(--tx);font-weight:600;overflow-wrap:anywhere}td small{display:block;color:var(--mu)}td .al{margin-top:4px;font-size:12px;padding:4px 8px}
td .score{width:40px;height:40px;font-size:16px;margin-left:auto}
@media(max-width:600px){th:first-child,td:first-child{min-width:148px;max-width:148px}li{grid-template-columns:56px minmax(0,1fr)}.btn{grid-column:1/-1;order:3}dl{grid-template-columns:repeat(2,minmax(0,1fr))}}
</style></head><body><main>
<header>__SYM__<div><h1>__TITLE__</h1><p>__N__ posted in the last __DAYS__ days. Read on __DATE__. None has been contacted.</p></div></header>
<details id="how"><summary>What each item means</summary>
<p><b>Invite score:</b> 0 to 100. Higher is better. It combines who comments (35 points), product questions (20), engagement (15) and posting frequency (15), converted to 100.</p>
<p><b>Commenters in your audience:</b> "4 of 6 people" means 4 of the 6 who commented seem to be in your audience (__AUDIENCE__). It is a guess from the name and the text.</p>
<p><b>Likes and comments on a typical post:</b> the middle value of the latest posts (up to 9), not the average.</p>
<p><b>Followers who like or comment:</b> out of every 100 followers, how many react to a post.</p>
<p>Views, reach and shares are not measured: they do not show without logging in.</p></details>
<noscript><p>This list needs JavaScript.</p></noscript>
<div class="bar">
<input id="q" type="search" placeholder="Search by name or topic" aria-label="Search by name or topic">
<select id="sort" aria-label="Sort by">
<option value="score">Sort: highest score</option><option value="f">Sort: most followers</option><option value="-f">Sort: fewest followers</option><option value="own">Sort: most audience commenters</option><option value="buy">Sort: most product questions</option><option value="lk">Sort: most likes</option><option value="cm">Sort: most comments</option><option value="eng">Sort: most engaged followers</option><option value="days">Sort: latest post</option><option value="h">Sort: name A to Z</option>
</select>
<button id="fb" type="button" aria-expanded="false" aria-controls="panel">Filters</button>
</div>
<div id="panel" hidden>
<label>Minimum score<input id="score" type="number" min="0" inputmode="numeric"></label>
<label__NOTYPE__>Type<select id="type"><option value="">All</option>__TYPES__</select></label>
<label>Ask about price or where to buy<select id="buy"><option value="">Any</option><option value="15">Yes or a lot</option><option value="10">At least somewhat</option></select></label>
<label>Alerts<select id="al"><option value="">Show all</option><option value="0">Only without alerts</option></select></label>
<label>Followers up to<input id="fmax" type="number" min="0" inputmode="numeric"></label>
<label>Likes, minimum<input id="lk" type="number" min="0" inputmode="numeric"></label>
<label>Comments, minimum<input id="cm" type="number" min="0" inputmode="numeric"></label>
</div>
<div id="chips"></div>
<div id="view" role="group" aria-label="View"><button type="button" data-v="list" aria-pressed="true">List</button><button type="button" data-v="table" aria-pressed="false">Table</button></div>
<p id="n" aria-live="polite"></p>
<ol id="b"></ol>
<div id="tw" hidden><table><thead><tr id="th"></tr></thead><tbody id="tb"></tbody></table></div>
</main>
<script>
const D=__DATA__;
const BUY={20:"A lot",15:"Yes",10:"Somewhat",5:"Little",0:"No"};
const F={score:"Score from",type:"Type",buy:"Ask about price",al:"Alerts",fmax:"Followers up to",lk:"Likes from",cm:"Comments from"};
const TRI='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3 2 21h20L12 3Zm0 7v5m0 3v.5"/></svg>';
const COLS=[["h","Profile"],["score","Invite score"],["f","Followers"],["own","Commenters in your audience"],["buy","Ask about price or where to buy?"],["eng","Followers who like or comment"],["lk","Likes on a typical post"],["cm","Comments on a typical post"],["days","Last post"]];
const $=i=>document.getElementById(i),nf=n=>n.toLocaleString("en-US");
const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const day=d=>new Date(d+"T12:00:00").toLocaleDateString("en-US",{month:"short",day:"numeric"});
const who=x=>x.tot?x.fp+" of "+x.tot+" people":"no comments";
const tier=x=>x.score>=75?"hi":x.score>=60?"mid":"";
const link=x=>`href="https://www.instagram.com/${encodeURIComponent(x.h)}/" target="_blank" rel="noopener"`;
const alerts=x=>x.al.map(a=>`<div class="al">${TRI}<span>${esc(a)}</span></div>`).join("");
const stat=(t,d)=>`<div><dt>${t}</dt><dd>${d}</dd></div>`;
let view="list";try{view=localStorage.getItem("view")==="table"?"table":"list"}catch(e){}
function setView(v){view=v;try{localStorage.setItem("view",v)}catch(e){}$("b").hidden=v!=="list";$("tw").hidden=v!=="table";document.querySelectorAll("#view button").forEach(x=>x.setAttribute("aria-pressed",x.dataset.v===v))}
function table(r){
 const s=$("sort").value,k=s.replace("-","");
 $("th").innerHTML=COLS.map(([c,l])=>{const on=c===k,up=s==="-f"||c==="days"||c==="h";return `<th scope="col" aria-sort="${on?(up?"ascending":"descending"):"none"}"><button type="button" data-k="${c}">${l}${on?(up?" \u25b2":" \u25bc"):""}</button></th>`}).join("");
 $("tb").innerHTML=r.map(x=>`<tr><td><a ${link(x)}>@${esc(x.h)}</a><small>${x.type?esc(x.type)+". ":""}${esc(x.desc)}</small>${alerts(x)}</td><td><div class="score ${tier(x)}">${x.score}</div></td><td>${nf(x.f)}</td><td>${who(x)}</td><td>${BUY[x.buy]}</td><td>${nf(x.eng)}%</td><td>${nf(x.lk)}</td><td>${nf(x.cm)}</td><td>${day(x.last)}</td></tr>`).join("")||'<tr><td colspan="9">No profile matches these filters.</td></tr>';
}
function draw(){
 const q=$("q").value.trim().toLowerCase(),num=i=>$(i).value===""?null:+$(i).value;
 const r=D.filter(x=>(!q||(x.h+" "+x.desc).toLowerCase().includes(q))&&(!$("type").value||x.type===$("type").value)&&["score","lk","cm","buy"].every(m=>num(m)===null||x[m]>=num(m))&&(num("fmax")===null||x.f<=num("fmax"))&&($("al").value!=="0"||!x.al.length));
 const s=$("sort").value,k=s.replace("-",""),up=s==="-f"||s==="days";
 r.sort((a,b)=>(k==="h"?a.h.localeCompare(b.h):(up?a[k]-b[k]:b[k]-a[k]))||b.score-a.score);
 $("b").innerHTML=r.map(x=>`<li><div class="score ${tier(x)}" aria-label="Invite score: ${x.score} of 100">${x.score}</div>
<div class="who"><h2>@${esc(x.h)}</h2><p>${x.type?esc(x.type)+", ":""}${nf(x.f)} followers</p><p>${esc(x.desc)}</p></div>
<a class="btn" ${link(x)}>Open profile</a>
${x.al.length?`<div class="alerts">${alerts(x)}</div>`:""}
<dl>${stat("Commenters in your audience",who(x))+stat("Ask about price or where to buy?",BUY[x.buy])+stat("Followers who like or comment",nf(x.eng)+"%")+stat("Likes on a typical post",nf(x.lk))+stat("Comments on a typical post",nf(x.cm))+stat("Last post",day(x.last))}</dl></li>`).join("")||'<li><p style="grid-column:1/-1;margin:0">No profile matches these filters. Tap a filter to remove it.</p></li>';
 table(r);
 const on=Object.keys(F).filter(i=>$(i).value!=="");
 $("chips").innerHTML=on.map(i=>`<button type="button" data-c="${i}" aria-label="Remove filter ${F[i]}">${F[i]}: ${esc($(i).tagName==="SELECT"?$(i).selectedOptions[0].text:$(i).value)} \u00d7</button>`).join("");
 $("fb").textContent=on.length?`Filters (${on.length})`:"Filters";
 $("n").textContent=`Showing ${r.length} of ${D.length}.`;
}
$("view").addEventListener("click",e=>{const b=e.target.closest("button");if(b)setView(b.dataset.v)});
$("th").addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;const k=b.dataset.k;$("sort").value=k==="f"&&$("sort").value==="f"?"-f":k;draw();document.querySelector(`#th [data-k="${k}"]`).focus()});
setView(view);
["q","sort","panel"].forEach(i=>$(i).addEventListener("input",draw));
$("chips").addEventListener("click",e=>{const b=e.target.closest("button");if(b){$(b.dataset.c).value="";draw();$("fb").focus()}});
$("fb").addEventListener("click",()=>{const o=$("panel").hidden;$("panel").hidden=!o;$("fb").setAttribute("aria-expanded",o)});
draw();
</script></body></html>'''
today=datetime.date.fromisoformat(c['date']); max_days=int(c.get('max_days',7))
rows=[]; out=[]
for p in c['profiles']:
    days=(today-datetime.date.fromisoformat(p['last_post'])).days
    if days>max_days: out.append(p['h']); continue
    eng=(p['lk']+p['cm'])/p['f']*100 if p['f'] else 0
    own=p['fp']/p['tot']*100 if p['tot'] else 0
    freq=(15 if p.get('posts14',0)>=4 else 10) if days<=7 else (5 if days<=30 else 0)
    score=round((35*min(own,30)/30+p['buy']+15*min(eng/2,1)+freq)/85*100)
    al=list(p.get('alerts',[]))
    if eng<0.1: al.insert(0,'Followers barely react')
    if p['tot']<5: al.append(f"Small sample ({p['tot']} commenters)" if p['tot'] else 'No comments to measure')
    rows.append(dict(p,type=p.get('type',''),score=score,own=round(own),eng=round(eng,2),days=days,last=p['last_post'],al=al))
rows.sort(key=lambda r:(-r['score'],-r['eng']))
b=c.get('brand',{}); e=html.escape
accent=b.get('accent','#0E1730'); ink=b.get('ink','#22201E')
f1=b.get('title_font','Manrope'); f2=b.get('font','Inter')
sym=b.get('symbol_svg')
if sym:
    sym='<img class="logo" alt="" src="data:image/svg+xml,'+urllib.parse.quote(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),sym),encoding='utf-8').read())+'">'
else:
    sym=f'<svg class="logo" viewBox="0 0 48 48" aria-hidden="true" style="fill:none"><rect width="48" height="48" rx="12" style="fill:{accent}"/><g style="fill:none;stroke:#FFFFFF;stroke-width:3.5;stroke-linecap:round"><circle cx="24" cy="18" r="7"/><path d="M12 37c2-7.5 6.5-10.5 12-10.5s10 3 12 10.5"/></g></svg>'
types=''.join(f'<option>{e(t)}</option>' for t in sorted({r['type'] for r in rows if r['type']}))
for k,v in {'__SYM__':sym,'__TITLE__':e(c.get('title','Find influencers')),'__N__':f"{len(rows)} creators",'__DAYS__':str(max_days),'__DATE__':today.strftime('%b %d, %Y'),
 '__AUDIENCE__':e(c.get('audience','whoever buys what you sell')),'__ACCENT__':accent,'__INK__':ink,'__PAPER__':b.get('paper','#F7F4EF'),
 '__F1__':f1.replace(' ','+'),'__F2__':f2.replace(' ','+'),'__FONT1__':f1,'__FONT2__':f2,'__TYPES__':types,'__NOTYPE__':'' if types else ' hidden'}.items():
    TPL=TPL.replace(k,v)
TPL=TPL.replace('__DATA__',json.dumps(rows,ensure_ascii=False).replace('</','<\\/'))
open(sys.argv[2],'w',encoding='utf-8').write(TPL)
print(f"{len(rows)} on the page, {len(out)} left out as inactive: {', '.join(out) or '-'}")
