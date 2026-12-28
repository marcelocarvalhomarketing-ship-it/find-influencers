(async()=>{let L=[];for(let i=0;i<14;i++){await new Promise(r=>setTimeout(r,450));L=document.body.innerText.split(/Mais posts de|More posts from/)[0].split('\n').map(s=>s.trim());if(L.filter(s=>(s==='Responder'||s==='Reply')).length>0&&i>3)break;}
const out=[];const T=/^\d+\s?(sem|w|d|h|min|m|s)$/;
for(let i=0;i<L.length;i++){if(T.test(L[i])){let j=i-1;while(j>=0&&!L[j])j--;const u=L[j];let k=i+1;const tx=[];while(k<L.length&&!/^(Responder|Reply|\d+ curtidas?|\d+ likes?|Curtir|Like)$/.test(L[k])&&!T.test(L[k])){if(L[k])tx.push(L[k]);k++;}if(k<L.length&&!T.test(L[k]))out.push(u+': '+tx.join(' ').slice(0,60));i=k;}}
const h=location.pathname.split('/')[1];const res=[...new Set(out)].filter(s=>!s.startsWith(h+':')).slice(0,18);
return h+' '+res.length+' | '+res.join(' | ')})()
