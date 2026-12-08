"""Daily 5-question challenge (/practice/daily-challenge/): the same five questions for everyone each day,
drawn from the practice games' question banks, with a streak saved on the device. Rendered by build.py."""
import json
from practice_content import GEO, HIST, FAL_Q, FALLACIES, FAL_CLASH


def game():
    geo = json.dumps([[c, cap, reg] for c, cap, reg in GEO], ensure_ascii=False)
    hist = json.dumps([[y, t] for y, t, era, ap in HIST if not ap], ensure_ascii=False)
    fal = json.dumps([[q, k, why] for q, k, why in FAL_Q], ensure_ascii=False)
    names = json.dumps({k: v[0] for k, v in FALLACIES.items()}, ensure_ascii=False)
    clash = json.dumps(FAL_CLASH)
    return '''<div class="game" id="dc">
 <div id="dcStart">
  <h2>Today’s challenge</h2><p class="gsub" id="dcDate"></p>
  <div class="dcstreak" id="dcStreak"></div>
  <ol class="dcplan"><li>➕ Quick math</li><li>％ Percent</li><li>🌍 Geography</li><li>🏛️ History</li><li>🧠 Logic</li></ol>
  <button class="gbtn" id="dcGo" type="button">Start today’s 5 questions</button>
  <p class="gsub" style="text-align:center;margin:10px 0 0">Everyone gets the same questions today. A new set comes at midnight.</p>
 </div>
 <div id="dcPlay" hidden>
  <div class="gtop"><span id="dcNum">Question 1 of 5</span><span id="dcCat"></span></div>
  <div class="gbar"><i id="dcBar"></i></div>
  <div class="gq2" id="dcQ"></div>
  <div class="gopts" id="dcOpts"></div>
  <div class="gfb" id="dcFb"></div>
  <button class="gbtn" id="dcNext" type="button" hidden>Next</button>
 </div>
 <div id="dcDone" class="gres" hidden>
  <p class="glabel">Today’s score</p>
  <div class="gbig" id="dcScore"></div>
  <div class="dcrow" id="dcRow"></div>
  <div class="dcstreak" id="dcStreak2"></div>
  <ul class="gmiss" id="dcList"></ul>
  <div class="grow"><button class="gbtn" id="dcShare" type="button">Share my score</button><a class="gbtn ghost" href="/practice/" style="text-align:center;text-decoration:none">More practice</a></div>
  <p class="gsub" style="text-align:center;margin:12px 0 0" id="dcNext2"></p>
 </div>
</div>
<style>
#dc [hidden]{display:none!important}
.dcstreak{display:flex;justify-content:center;gap:10px;flex-wrap:wrap;margin:4px 0 14px}.dcstreak span{background:#FFF4E0;border:1px solid #F3D9A6;border-radius:999px;padding:6px 12px;font-weight:700;font-size:15px}
.dcplan{list-style:none;padding:0;margin:0 0 16px;display:grid;grid-template-columns:repeat(5,1fr);gap:6px;text-align:center;font-size:13px;font-weight:700;color:var(--muted)}
.dcplan li{border:1px solid var(--line);border-radius:10px;padding:8px 2px}
.dcrow{font-size:30px;letter-spacing:4px;margin:2px 0 10px}
@media(max-width:420px){.dcplan{grid-template-columns:repeat(3,1fr)}}
</style>
<script>
(()=>{
const GEO=''' + geo + ''',HIST=''' + hist + ''',FAL=''' + fal + ''',FN=''' + names + ''',CL=''' + clash + ''';
const $=s=>document.querySelector('#dc '+s);
const KEY='quizpolice.daily.v1';
const pad=n=>String(n).padStart(2,'0');
const today=()=>{const d=new Date();return d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate())};
const dayBefore=s=>{const d=new Date(s+'T12:00:00');d.setDate(d.getDate()-1);return d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate())};
function rng(seed){let h=1779033703^seed.length;for(let i=0;i<seed.length;i++){h=Math.imul(h^seed.charCodeAt(i),3432918353);h=h<<13|h>>>19}
  let a=h>>>0;return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function make(day){const R=rng('qp-daily-'+day), pick=a=>a[Math.floor(R()*a.length)], int=(a,b)=>a+Math.floor(R()*(b-a+1));
  const shuf=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(R()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
  const near=(ans,spread)=>{const s=new Set([ans]);let g=0;while(s.size<4&&g++<200){const d=int(1,spread)*(R()<.5?-1:1);if(ans+d>=0)s.add(ans+d)}return shuf([...s]).map(String)};
  const Q=[];
  // 1 quick math
  { const k=int(0,3); let q,a;
    if(k===0){const x=int(6,12),y=int(6,12);q=x+' × '+y;a=x*y}
    else if(k===1){const x=int(24,89),y=int(13,58);q=x+' + '+y;a=x+y}
    else if(k===2){const x=int(61,140),y=int(18,59);q=x+' − '+y;a=x-y}
    else {const y=int(3,12),a0=int(4,12);q=(y*a0)+' ÷ '+y;a=a0}
    Q.push({cat:'➕ Quick math',q:q+' = ?',opts:near(a,k===0?8:6),ans:String(a),why:q+' = '+a}); }
  // 2 percent
  { const p=pick([10,20,25,50,75,5,15,30,40]), base=pick([40,60,80,120,160,200,240,300,400,500,800]); const a=p*base/100;
    if(Number.isInteger(a)) Q.push({cat:'％ Percent',q:'What is '+p+'% of '+base+'?',opts:near(a,Math.max(4,Math.round(a/3))),ans:String(a),why:p+'% of '+base+' = '+base+' × '+p+' ÷ 100 = '+a});
    else Q.push({cat:'％ Percent',q:'What is 10% of 250?',opts:['25','2.5','250','35'].sort(()=>R()-.5),ans:'25',why:'10% of 250 = 250 ÷ 10 = 25'}); }
  // 3 geography
  { const c=pick(GEO), same=GEO.filter(x=>x[2]===c[2]&&x[0]!==c[0]), pool=shuf(same.length>=3?same:GEO.filter(x=>x[0]!==c[0])).slice(0,3);
    Q.push({cat:'🌍 Geography',q:'What is the capital of '+c[0]+'?',opts:shuf([c[1]].concat(pool.map(x=>x[1]))),ans:c[1],why:'The capital of '+c[0]+' is '+c[1]+'.'}); }
  // 4 history: which came first
  { let a,b,g=0; do{a=pick(HIST);b=pick(HIST)}while((a===b||Math.abs(a[0]-b[0])<40)&&g++<100);
    const yr=y=>y<0?(-y)+' BCE':String(y); const first=a[0]<b[0]?a:b;
    Q.push({cat:'🏛️ History',q:'Which came first?',opts:shuf([a[1],b[1]]),ans:first[1],why:a[1]+' ('+yr(a[0])+'); '+b[1]+' ('+yr(b[0])+').'}); }
  // 5 logic: name the fallacy
  { const f=pick(FAL), bad=new Set([f[1]]); CL.forEach(p=>{if(p.includes(f[1]))p.forEach(x=>bad.add(x))});
    const others=shuf(Object.keys(FN).filter(k=>!bad.has(k))).slice(0,3);
    Q.push({cat:'🧠 Logic',q:f[0],sub:'Which logical fallacy is this?',opts:shuf([f[1]].concat(others)).map(k=>FN[k]),ans:FN[f[1]],why:FN[f[1]]+': '+f[2]}); }
  return Q }
const load=()=>{try{return JSON.parse(localStorage.getItem(KEY))||{}}catch(e){return{}}};
const save=s=>{try{localStorage.setItem(KEY,JSON.stringify(s))}catch(e){}};
const day=today(), Q=make(day); let i=0, got=[];
const S=load();
const nice=new Date(day+'T12:00:00').toLocaleDateString([], {weekday:'long',month:'long',day:'numeric'});
$('#dcDate').textContent=nice+' · 5 questions · about 2 minutes';
function streakHTML(s){ const cur=(s.last===day||s.last===dayBefore(day))?(s.streak||0):0;
  return '<span>🔥 Streak: '+cur+' day'+(cur===1?'':'s')+'</span><span>🏆 Best: '+(s.best||0)+'</span>'+(s.played?'<span>📅 Played: '+s.played+'</span>':'') }
$('#dcStreak').innerHTML=streakHTML(S);
function show(){ const q=Q[i]; $('#dcNum').textContent='Question '+(i+1)+' of 5'; $('#dcCat').textContent=q.cat; $('#dcBar').style.width=(i/5*100)+'%';
  $('#dcQ').innerHTML=(q.sub?'<span style="display:block;font-size:15px;font-weight:600;color:var(--muted);margin-bottom:8px">'+q.sub+'</span>':'')+'<span>'+q.q.replace(/</g,'&lt;')+'</span>';
  $('#dcQ').style.fontSize=q.q.length>90?'18px':''; $('#dcFb').textContent=''; $('#dcNext').hidden=true;
  $('#dcOpts').innerHTML=q.opts.map(o=>'<button type="button">'+o.replace(/</g,'&lt;')+'</button>').join('');
  $('#dcOpts').style.gridTemplateColumns=q.opts.some(o=>o.length>26)?'1fr':'';
  $('#dcOpts').querySelectorAll('button').forEach(b=>b.onclick=()=>{ const ok=b.textContent===q.ans; got.push(ok);
    $('#dcOpts').querySelectorAll('button').forEach(x=>{x.disabled=true; if(x.textContent===q.ans)x.classList.add('ok')}); if(!ok)b.classList.add('bad');
    $('#dcFb').textContent=ok?'✓ Correct!':'✗ The answer is '+q.ans+'.'; $('#dcFb').style.color=ok?'#2e9e5b':'#d64545';
    $('#dcNext').hidden=false; $('#dcNext').textContent=i<4?'Next':'See my score'; $('#dcNext').focus(); }) }
$('#dcGo').onclick=()=>{ i=0; got=[]; $('#dcStart').hidden=true; $('#dcPlay').hidden=false; show() };
$('#dcNext').onclick=()=>{ i++; if(i<5) show(); else finish() };
function finish(){ const s=load(), score=got.filter(Boolean).length;
  if(s.last!==day){ s.streak=(s.last===dayBefore(day))?(s.streak||0)+1:1; s.best=Math.max(s.best||0,s.streak); s.played=(s.played||0)+1; s.last=day; }
  s.today={day,got,score}; save(s); result(s) }
function result(s){ const r=s.today, score=r.score;
  $('#dcStart').hidden=true; $('#dcPlay').hidden=true; $('#dcDone').hidden=false;
  $('#dcScore').textContent=score+' / 5'; $('#dcRow').textContent=r.got.map(x=>x?'🟩':'🟥').join('');
  $('#dcStreak2').innerHTML=streakHTML(s);
  $('#dcList').innerHTML=Q.map((q,k)=>'<li>'+(r.got[k]?'✅':'❌')+' <b>'+q.cat+'</b>: '+q.why.replace(/</g,'&lt;')+'</li>').join('');
  const left=()=>{const n=new Date(),m=new Date(n);m.setHours(24,0,0,0);const d=m-n,h=Math.floor(d/3600000),mi=Math.floor(d%3600000/60000);return h+' h '+mi+' min'};
  const tick=()=>$('#dcNext2').textContent='Come back tomorrow for a new challenge. Next one in '+left()+'.'; tick(); setInterval(tick,30000);
  $('#dcShare').onclick=async()=>{ const txt='QuizPolice Daily Challenge, '+nice+': '+score+'/5 '+r.got.map(x=>x?'🟩':'🟥').join('')+(s.streak>1?' 🔥'+s.streak:'')+'\\n'+location.origin+'/practice/daily-challenge/';
    if(navigator.share){ try{ await navigator.share({text:txt}); return }catch(e){ if(e&&e.name==='AbortError') return } }
    try{ await navigator.clipboard.writeText(txt); $('#dcShare').textContent='Copied ✓'; setTimeout(()=>$('#dcShare').textContent='Share my score',2000) }catch(e){ prompt('Copy your score:',txt) } } }
if(S.today&&S.today.day===day) result(S);
})();
</script>'''


TEXT = '''<h2>How the daily challenge works</h2>
<p>Every day there are five new questions: one quick math problem, one percent question, one geography question, one history question and one logic puzzle. Everyone who plays on the same day gets the same five questions, and a new set appears at midnight, your time. It takes about two minutes.</p>
<ul><li><b>One try a day.</b> Your score for today is saved, so you can come back to see your answers, but you can’t replay today’s questions.</li>
<li><b>Keep your streak.</b> Play on back-to-back days to build a streak. Miss a day and it starts again from 1, but your best streak is kept.</li>
<li><b>Learn from every answer.</b> After the fifth question you see the right answer and a short explanation for each one.</li>
<li><b>Share your score</b> as a row of green and red squares, without giving away the answers.</li></ul>

<h2>Why five questions a day works</h2>
<p>Five questions sounds small, and that’s the point. Short, regular practice is one of the most reliable ways to remember what you learn:</p>
<ul><li><b>Retrieval practice.</b> Answering a question from memory strengthens that memory far more than reading the answer again.</li>
<li><b>Spacing.</b> A little every day beats a lot once a week, because each day you come back just as you are starting to forget.</li>
<li><b>Mixed questions.</b> Jumping between math, geography, history and logic makes your brain choose the right approach each time, which is exactly what a real test asks of you.</li>
<li><b>A habit you keep.</b> Two minutes is easy to fit in before class, on the bus or after dinner. A streak makes it easy to keep going.</li></ul>
<p>Read more in <a href="/guides/how-to-study-for-a-quiz/">How to Study for a Quiz: 7 Tips That Actually Work</a>.</p>

<h2>What the questions cover</h2>
<table class="ptable"><thead><tr><th>Question</th><th>What you practice</th><th>Full game</th></tr></thead><tbody>
<tr><td>➕ Quick math</td><td>Times tables, two-digit adding and subtracting, division facts</td><td><a href="/practice/math-sprint/">Math Sprint</a></td></tr>
<tr><td>％ Percent</td><td>Finding a percentage of a number in your head</td><td><a href="/practice/percent-sprint/">Percent &amp; Estimation Sprint</a></td></tr>
<tr><td>🌍 Geography</td><td>Capital cities from every continent</td><td><a href="/practice/geography/">Geography Practice</a></td></tr>
<tr><td>🏛️ History</td><td>Putting key events from world history in order</td><td><a href="/practice/world-history/">World History Timeline</a></td></tr>
<tr><td>🧠 Logic</td><td>Spotting common logical fallacies in everyday arguments</td><td><a href="/practice/spot-the-fallacy/">Spot the Fallacy</a></td></tr>
</tbody></table>

<h2>For teachers</h2>
<p>Because everyone gets the same five questions on the same day, the daily challenge works well as a two-minute warm-up:</p>
<ul><li><b>Project it at the start of class</b> and let the class vote on each answer before you tap.</li>
<li><b>Talk about the logic question.</b> It’s often the one that starts the best discussion: why is it a fallacy, and how would you fix the argument?</li>
<li><b>Class streak.</b> Play it together every day and keep a class streak on the board.</li>
<li><b>Early finishers</b> can play it on their own phones while others finish a task.</li></ul>
<p>When it’s time for a real quiz on Google Forms, Microsoft Forms or Wayground, <a href="/teacher/">QuizPolice</a> lets you see when students leave the quiz, for free.</p>

<h2>Questions</h2>
<p><b>Is it free?</b> Yes. No sign-up, no app to install, and no in-app purchases.</p>
<p><b>Where is my streak saved?</b> Only in the browser on your device. If you clear your browser data or switch phones, your streak starts again. We don’t collect names or scores.</p>
<p><b>When does a new challenge start?</b> At midnight on your device’s clock. The countdown on the score screen shows how long is left.</p>
<p><b>I think an answer is wrong.</b> Please <a href="/contact/">tell us</a> which question it was and the date.</p>'''

PAGE = ('/practice/daily-challenge/', 'Daily Challenge: 5 Quick Questions a Day (Math, Geography, History, Logic)',
        'A free daily challenge for students: five new questions every day in math, percent, geography, history and logic. Keep a streak, share your score. No sign-up.',
        'Daily Challenge', game, TEXT)
