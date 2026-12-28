(async()=>{
const h=location.pathname.split('/')[1];
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
let links=[];for(let i=0;i<12;i++){await sleep(600);links=[...new Set([...document.querySelectorAll('a[href*="/p/"],a[href*="/reel/"]')].map(a=>a.getAttribute('href')))];if(links.length>=12&&i>3)break;}
links=links.slice(0,12);
const txt=document.body.innerText;
const fol=(txt.match(/([\d.,]+(?:\s(?:mil|mi)|[KM])?)\s(?:seguidor|follower)/)||[])[1];
const bio=txt.split(/seguindo|following/)[1]?.split(/(?:Seguir|Follow)\n/)[0]?.replace(/\n/g,' | ').slice(0,300);
const num=s=>{if(!s)return null;s=s.replace(/,/g,'');return Math.round(parseFloat(s)*(/K/.test(s)?1000:/M/.test(s)?1e6:1))};
const posts=[];
for(const u of links){try{const t=await (await fetch(u)).text();const d=new DOMParser().parseFromString(t,'text/html');const m=d.querySelector('meta[name="description"]')?.content||'';
const x=m.match(/^(?:([\d.,]+[KM]?) likes?, ([\d.,]+[KM]?) comments? - )?(\S+) (?:no|on|em) ([A-Za-z]+ \d+, \d{4})(?::\s*"?([\s\S]*))?/);
if(x)posts.push({u,l:num(x[1]),c:num(x[2]),o:x[3],d:new Date(x[4]).toISOString().slice(0,10),cap:(x[5]||'').replace(/\s+/g,' ').slice(0,90)});else posts.push({u,raw:m.slice(0,120)});}catch(e){posts.push({u,err:e.message})}await sleep(250);}
localStorage['fn_'+h]=JSON.stringify({h,fol,bio,posts});
return h+' | '+fol+' | '+bio+'\n'+posts.map((p,i)=>p.d?i+' '+p.d+' '+(p.l??'hidden')+'/'+(p.c??'hidden')+(p.o!==h?' @'+p.o:'')+' '+p.u+' '+p.cap.slice(0,40):i+' '+(p.raw||p.err)).join('\n');
})()
