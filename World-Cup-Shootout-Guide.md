# World Cup Shootout: setup guide

A penalty shootout soccer game that runs in a phone's web browser. You're drawn a random national team and play four shootouts, from the round of 16 to the final. Swipe up from the ball to shoot, and tap the goal to dive and save.

It works on iPhone and Android and doesn't need an app store. The phone needs an internet connection the first time the game loads (for its font). After that the game itself runs on the phone.

## Option 1: Open the Claude link (easiest)

The game is already published here:

**https://claude.ai/artifact/PMvVzgP69hPrRLEWkC9iQh**

1. If the phone is signed in to the same Claude account, just open that link in the phone's browser.
2. If it isn't, open the link on the account that made it, use **Share** to turn on link sharing, then send the shared link to the phone.
3. To make it feel like an app, add it to the home screen:
   - **iPhone (Safari):** tap the Share icon, then **Add to Home Screen**.
   - **Android (Chrome):** tap the three-dot menu, then **Add to Home screen**.

## Option 2: Host the file yourself (no Claude account needed)

Phones often won't run a game opened straight from a downloaded file, so the reliable route is to put the file on a free web host and open its link.

1. On a computer, copy everything in the code block at the end of this guide (from `<!DOCTYPE html>` to `</html>`).
2. Paste it into a plain text editor and save it as **`index.html`**. On a Mac, use TextEdit with **Format → Make Plain Text** first; on Windows, use Notepad.
3. Put it online with any free static host. Two simple ones:
   - **Netlify Drop** (app.netlify.com/drop): make a folder containing `index.html`, drag the folder onto the page, and it gives you a link.
   - **GitHub Pages**: create a repository, upload `index.html`, and turn on Pages in the repository settings.
4. Open the link on the phone and add it to the home screen as in Option 1.

## How to play

- **Pick a team:** tap **Draw another team** until you like your team, choose a difficulty, then tap **Start tournament**.
- **Shooting:** swipe up from the ball. Where you swipe is where it goes. A faster swipe shoots higher, and a very fast one goes over the bar. Curve your swipe to bend the ball.
- **Saving:** when the other team shoots, tap the spot in the goal where you want to dive. Wait to see the kick, or guess early. On Normal and Hard, the computer sometimes notices an early dive and shoots the other way.
- **Rules:** five kicks each. If it's tied after five, it's sudden death. Win four matches in a row to win the World Cup. The other team's keeper gets a little better every round.
- **Record:** the game remembers how many World Cups you've won on that phone and browser.

## Troubleshooting

- **The screen is blank or the game won't respond:** make sure the file was saved as `.html` (not `.txt`) and that you're opening it from a web link, not from the Files or Downloads app.
- **The text looks plain:** the phone was offline when the game loaded. Reconnect and reload.
- **The record disappeared:** it's stored in the browser, so private browsing or clearing browser data erases it.

## Full game code

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>World Cup shootout</title>
<meta name="claude:search" content="A World Cup penalty shootout soccer game played in the browser. You are drawn a random national team from every confederation and must win four shootouts against random opponents, from the round of 16 to the final. Swipe from the ball to shoot and tap the goal to dive and save. Clean, modern look with a striped pitch, a crowd in both teams’ colors and a goal drawn in perspective. Also called a penalty kick or football tournament mini game.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#E9EFEA; --ink:#12261A; --muted:#5B6E62; --surface:#FFFFFF; --line:#D3DDD6;
  --you:#2F55E4; --cpu:#E8931B; --goal:#1F9D55; --miss:#C3CEC7;
  --stand:#D8E3E7; --stand2:#CCD9DE; --board:#1D3B2A; --pitchA:#3C9A5F; --pitchB:#358F57;
  --chalk:rgba(255,255,255,.82); --net:rgba(255,255,255,.5); --post:#FFFFFF;
  color-scheme:light;
  box-sizing:border-box;
  padding-top:env(safe-area-inset-top,0px);
  padding-bottom:env(safe-area-inset-bottom,0px);
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    --bg:#0F1713; --ink:#E8F0EA; --muted:#93A79A; --surface:#18241D; --line:#2A3A30;
    --you:#7390FF; --cpu:#F5B54A; --goal:#3DD07F; --miss:#3A4A40;
    --stand:#17232C; --stand2:#1D2A34; --board:#0E2418; --pitchA:#2C7A49; --pitchB:#276F42;
    --chalk:rgba(255,255,255,.75); --net:rgba(255,255,255,.4); --post:#F2F5F3;
    color-scheme:dark;
  }
}
:root[data-theme="dark"]{
  --bg:#0F1713; --ink:#E8F0EA; --muted:#93A79A; --surface:#18241D; --line:#2A3A30;
  --you:#7390FF; --cpu:#F5B54A; --goal:#3DD07F; --miss:#3A4A40;
  --stand:#17232C; --stand2:#1D2A34; --board:#0E2418; --pitchA:#2C7A49; --pitchB:#276F42;
  --chalk:rgba(255,255,255,.75); --net:rgba(255,255,255,.4); --post:#F2F5F3;
  color-scheme:dark;
}
*,*::before,*::after{box-sizing:inherit}
html,body{height:100%;margin:0}
body{
  background:var(--bg); color:var(--ink);
  font-family:"Archivo",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
  overflow:hidden; -webkit-user-select:none; user-select:none;
  -webkit-tap-highlight-color:transparent;
}
.app{height:100%;display:flex;flex-direction:column;max-width:900px;margin:0 auto}
.bar{
  display:grid;grid-template-columns:1fr auto 1fr;align-items:center;
  gap:4px 12px;padding:12px 16px 10px;
}
.side{display:flex;align-items:baseline;gap:8px}
.side.cpu{justify-content:flex-end}
.name{font-size:15px;font-weight:750;font-stretch:115%;color:var(--ink)}
.score{font-size:40px;line-height:1;font-weight:850;font-stretch:125%;font-variant-numeric:tabular-nums}
.kit{width:16px;height:16px;border-radius:50%;flex:none;align-self:center;box-shadow:inset 0 0 0 1px rgba(0,0,0,.18)}
.team{display:flex;align-items:center;gap:12px;margin:0 0 12px}
.team .kit{width:40px;height:40px}
.tname{font-size:22px;font-weight:800;font-stretch:115%;line-height:1.1}
.tconf{font-size:14px;color:var(--muted);margin-top:2px}
.vsx{font-size:14px;color:var(--muted);margin:-4px 0 10px 52px}
.path{list-style:none;margin:6px 0 20px;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:6px}
.path li{font-size:12px;line-height:1.25;color:var(--muted);border-top:3px solid var(--line);padding-top:6px}
.path li.done{border-color:var(--goal);color:var(--ink)}
.path li.now{border-color:var(--you);color:var(--ink);font-weight:700}
.btn.small{font-size:15px;padding:10px;margin:0 0 18px;border:1.5px solid var(--line)}
.mid{text-align:center}
.round{font-size:13px;color:var(--muted)}
.role{font-size:15px;font-weight:700;margin-top:2px;white-space:nowrap}
.dots{display:flex;gap:6px;flex-wrap:wrap}
.dots.cpu{justify-content:flex-end;grid-column:3}
.dots.you{grid-column:1}
.dot{width:12px;height:12px;border-radius:50%;border:2px solid var(--line)}
.dot.g{background:var(--goal);border-color:var(--goal)}
.dot.m{background:transparent;border-color:var(--miss);position:relative}
.dot.m::after{content:"";position:absolute;left:50%;top:50%;width:10px;height:2px;background:var(--miss);transform:translate(-50%,-50%) rotate(45deg)}
.stage{position:relative;flex:1;min-height:0}
canvas{position:absolute;inset:0;width:100%;height:100%;display:block;touch-action:none;cursor:pointer}
.toast{
  position:absolute;left:0;right:0;top:9%;text-align:center;pointer-events:none;
  font-size:clamp(34px,9vw,60px);font-weight:900;font-stretch:125%;letter-spacing:-.01em;
  opacity:0;transform:scale(.9);transition:opacity .18s ease,transform .25s cubic-bezier(.2,1.6,.4,1);
}
.toast.show{opacity:1;transform:scale(1)}
.toast.good{color:var(--goal)}
.hint{
  position:absolute;left:16px;right:16px;bottom:14px;margin:0;text-align:center;pointer-events:none;
  font-size:15px;line-height:1.4;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.35);
  transition:opacity .2s ease;
}
.hint.hide{opacity:0}
.sheet{
  position:fixed;inset:0;display:flex;align-items:center;justify-content:center;padding:20px;
  background:rgba(10,20,14,.45);z-index:20;
}
.sheet[hidden]{display:none}
.card{
  background:var(--surface);color:var(--ink);border-radius:22px;padding:28px 24px 22px;
  width:100%;max-width:380px;box-shadow:0 20px 50px rgba(0,0,0,.22);
}
.card h1,.card h2{margin:0 0 8px;font-weight:880;font-stretch:125%;line-height:.98;letter-spacing:-.015em}
.card h1{font-size:40px}
.card h2{font-size:36px}
.card p{margin:0 0 20px;color:var(--muted);font-size:16px;line-height:1.45}
.label{font-size:14px;font-weight:650;margin:0 0 8px;color:var(--ink)}
.seg{display:grid;grid-template-columns:repeat(3,1fr);background:var(--bg);border-radius:12px;padding:4px;margin-bottom:20px}
.seg button{
  font:inherit;font-size:15px;font-weight:600;border:0;background:transparent;color:var(--muted);
  padding:10px 0;border-radius:9px;cursor:pointer;
}
.seg button[aria-checked="true"]{background:var(--surface);color:var(--ink);box-shadow:0 1px 3px rgba(0,0,0,.12)}
.btn{
  display:block;width:100%;font:inherit;font-size:17px;font-weight:750;font-stretch:112%;
  border:0;border-radius:14px;padding:15px;cursor:pointer;
}
.btn.primary{background:var(--you);color:#fff}
.btn.ghost{background:transparent;color:var(--ink);margin-top:8px}
.record{font-size:14px!important;margin:14px 0 0!important;text-align:center}
button:focus-visible{outline:3px solid var(--you);outline-offset:2px}
@media (prefers-reduced-motion:reduce){.toast{transition:opacity .15s}.toast,.toast.show{transform:none}}
</style>
</head>
<body>
<div class="app">
  <header class="bar">
    <div class="side you"><span class="score" id="ys">0</span><span class="kit" id="yk"></span><span class="name" id="yn">You</span></div>
    <div class="mid"><div class="round" id="round">Round 1 of 5</div><div class="role" id="role">You’re shooting</div></div>
    <div class="side cpu"><span class="name" id="cn">CPU</span><span class="kit" id="ck"></span><span class="score" id="cs">0</span></div>
    <div class="dots you" id="yd" aria-label="Your kicks"></div>
    <div class="dots cpu" id="cd" aria-label="CPU kicks"></div>
  </header>
  <div class="stage" id="stage">
    <canvas id="pitch" aria-label="Penalty shootout pitch"></canvas>
    <div class="toast" id="toast" role="status" aria-live="polite"></div>
    <p class="hint hide" id="hint"></p>
  </div>
</div>

<div class="sheet" id="menu">
  <div class="card">
    <h1>World Cup shootout</h1>
    <p>Win four shootouts in a row, from the round of 16 to the final. Swipe up from the ball to shoot, and tap the goal to dive and save.</p>
    <div class="label">Your team</div>
    <div class="team" id="myTeam"></div>
    <button class="btn ghost small" id="reroll">Draw another team</button>
    <div class="label" id="diffLabel">Difficulty</div>
    <div class="seg" role="radiogroup" aria-labelledby="diffLabel">
      <button role="radio" data-d="easy" aria-checked="false">Easy</button>
      <button role="radio" data-d="normal" aria-checked="true">Normal</button>
      <button role="radio" data-d="hard" aria-checked="false">Hard</button>
    </div>
    <button class="btn primary" id="start">Start tournament</button>
    <p class="record" id="record" hidden></p>
  </div>
</div>

<div class="sheet" id="intro" hidden>
  <div class="card">
    <h2 id="introStage">Round of 16</h2>
    <ol class="path" id="path"></ol>
    <div class="team" id="introA"></div>
    <div class="vsx">vs</div>
    <div class="team" id="introB"></div>
    <button class="btn primary" id="kick" style="margin-top:20px">Kick off</button>
  </div>
</div>

<div class="sheet" id="end" hidden>
  <div class="card">
    <h2 id="endTitle">You win</h2>
    <p id="endText"></p>
    <button class="btn primary" id="again">Next match</button>
    <button class="btn ghost" id="change">Change team or difficulty</button>
  </div>
</div>

<script>
(function(){
const $=id=>document.getElementById(id);
const cv=$('pitch'), ctx=cv.getContext('2d'), stage=$('stage');
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const rand=(a,b)=>a+Math.random()*(b-a);
const lerp=(a,b,t)=>a+(b-a)*t;

/* colors from CSS tokens */
let C={};
function readColors(){
  const s=getComputedStyle(document.documentElement);
  ['you','cpu','stand','stand2','board','pitchA','pitchB','chalk','net','post','ink'].forEach(k=>C[k]=s.getPropertyValue('--'+k).trim());
}
readColors();
matchMedia('(prefers-color-scheme: dark)').addEventListener('change',readColors);

/* world: meters. X lateral, Y up, Z distance from goal line toward camera */
const GW=7.32, GH=2.44, CAMZ=14.5, CAMH=1.6, SPOT=11, BR=0.11, L=2.3, BODY=0.3;
let W=0,H=0,f=1,cx=0,hy=0;
function resize(){
  const r=stage.getBoundingClientRect();
  const dpr=Math.min(window.devicePixelRatio||1,2);
  W=r.width; H=r.height;
  cv.width=Math.round(W*dpr); cv.height=Math.round(H*dpr);
  ctx.setTransform(dpr,0,0,dpr,0,0);
  const ballY=H*0.8;
  const gw=Math.max(120,Math.min(W*0.86,620,(ballY-40)/1.02));
  f=gw*CAMZ/GW; cx=W/2; hy=ballY-f*CAMH/(CAMZ-SPOT);
}
new ResizeObserver(resize).observe(stage);
function P(X,Y,Z){const d=Math.max(CAMZ-Z,0.6);return{x:cx+f*X/d,y:hy+f*(CAMH-Y)/d,s:f/d};}

/* settings */
const DIFF={
  easy:  {guess:.28,react:200,dive:500,cpuMiss:.22,cpuT:.95,exploit:0},
  normal:{guess:.42,react:140,dive:440,cpuMiss:.14,cpuT:.8, exploit:.6},
  hard:  {guess:.58,react:90, dive:400,cpuMiss:.08,cpuT:.66,exploit:.85}
};
let diff='normal';

/* national teams from every confederation: name, code, confederation, shirt, trim */
const TEAMS=[
 ['Spain','ESP','UEFA','#C60B1E','#FFC400'],['France','FRA','UEFA','#1B2A6B','#FFFFFF'],['England','ENG','UEFA','#FFFFFF','#1B2A6B'],
 ['Germany','GER','UEFA','#FFFFFF','#1A1A1A'],['Portugal','POR','UEFA','#9E1B32','#006847'],['Netherlands','NED','UEFA','#F36C21','#1B2A6B'],
 ['Italy','ITA','UEFA','#1F5FBF','#FFFFFF'],['Belgium','BEL','UEFA','#C8102E','#FDDA24'],['Croatia','CRO','UEFA','#E21E26','#FFFFFF'],
 ['Switzerland','SUI','UEFA','#D52B1E','#FFFFFF'],['Denmark','DEN','UEFA','#C8102E','#FFFFFF'],['Norway','NOR','UEFA','#BA0C2F','#00205B'],
 ['Austria','AUT','UEFA','#ED2939','#FFFFFF'],['Scotland','SCO','UEFA','#1B2A5A','#FFFFFF'],['Serbia','SRB','UEFA','#C6363C','#0C4076'],
 ['Poland','POL','UEFA','#FFFFFF','#DC143C'],['Türkiye','TUR','UEFA','#E30A17','#FFFFFF'],['Ukraine','UKR','UEFA','#FFD500','#005BBB'],
 ['Argentina','ARG','CONMEBOL','#75AADB','#FFFFFF'],['Brazil','BRA','CONMEBOL','#FFDF00','#009C3B'],['Uruguay','URU','CONMEBOL','#5CBFEB','#1A1A1A'],
 ['Colombia','COL','CONMEBOL','#FCD116','#003893'],['Ecuador','ECU','CONMEBOL','#FFD100','#034EA2'],['Paraguay','PAR','CONMEBOL','#D52B1E','#FFFFFF'],
 ['Chile','CHI','CONMEBOL','#D52B1E','#0039A6'],['Peru','PER','CONMEBOL','#FFFFFF','#D91023'],
 ['United States','USA','CONCACAF','#FFFFFF','#0A3161'],['Mexico','MEX','CONCACAF','#006847','#CE1126'],['Canada','CAN','CONCACAF','#D80621','#FFFFFF'],
 ['Costa Rica','CRC','CONCACAF','#CE1126','#002B7F'],['Panama','PAN','CONCACAF','#DA121A','#072357'],['Jamaica','JAM','CONCACAF','#FED100','#009B3A'],
 ['Haiti','HAI','CONCACAF','#00209F','#D21034'],['Honduras','HON','CONCACAF','#FFFFFF','#0073CF'],
 ['Morocco','MAR','CAF','#C1272D','#006233'],['Senegal','SEN','CAF','#FFFFFF','#00853F'],['Nigeria','NGA','CAF','#008751','#FFFFFF'],
 ['Egypt','EGY','CAF','#CE1126','#FFFFFF'],['Ghana','GHA','CAF','#FFFFFF','#006B3F'],['Cameroon','CMR','CAF','#007A5E','#CE1126'],
 ['Algeria','ALG','CAF','#FFFFFF','#006233'],['Ivory Coast','CIV','CAF','#F77F00','#009E60'],['Tunisia','TUN','CAF','#E70013','#FFFFFF'],
 ['South Africa','RSA','CAF','#FFB81C','#007749'],['Cape Verde','CPV','CAF','#003893','#CF2027'],
 ['Japan','JPN','AFC','#1A2D7A','#FFFFFF'],['South Korea','KOR','AFC','#C60C30','#003478'],['Australia','AUS','AFC','#FFCD00','#00843D'],
 ['Iran','IRN','AFC','#FFFFFF','#DA0000'],['Saudi Arabia','KSA','AFC','#FFFFFF','#006C35'],['Qatar','QAT','AFC','#8A1538','#FFFFFF'],
 ['Jordan','JOR','AFC','#FFFFFF','#CE1126'],['Uzbekistan','UZB','AFC','#FFFFFF','#1EB53A'],['Iraq','IRQ','AFC','#FFFFFF','#007A3D'],
 ['New Zealand','NZL','OFC','#FFFFFF','#1A1A1A']
].map(([name,code,conf,c1,c2])=>({name,code,conf,c1,c2}));
const CONF={UEFA:'Europe',CONMEBOL:'South America',CONCACAF:'North and Central America',CAF:'Africa',AFC:'Asia',OFC:'Oceania'};
const STAGES=['Round of 16','Quarter-final','Semi-final','Final'];
const pick=a=>a[Math.floor(Math.random()*a.length)];
let myTeam=pick(TEAMS), opps=[], stageIdx=0, crowd=[], crowdJump=-1e9;
function drawBracket(){
  const pool=TEAMS.filter(t=>t!==myTeam).sort(()=>Math.random()-.5);
  opps=pool.slice(0,4); stageIdx=0;
}
const opp=()=>opps[stageIdx]||TEAMS[0];
function D(){
  const b=DIFF[diff], k=stageIdx;
  return {...b,guess:Math.min(.75,b.guess+k*0.04),cpuMiss:Math.max(.03,b.cpuMiss-k*0.02),cpuT:b.cpuT-k*0.02};
}
function kitBg(t){return `linear-gradient(135deg, ${t.c1} 0 55%, ${t.c2} 55% 100%)`;}
function teamHTML(t){return `<span class="kit" style="background:${kitBg(t)}"></span><div><div class="tname">${t.name}</div><div class="tconf">${t.conf} (${CONF[t.conf]})</div></div>`;}
function showMenuTeam(){$('myTeam').innerHTML=teamHTML(myTeam);}
function buildCrowd(){
  const cols=[myTeam.c1,myTeam.c2,opp().c1,opp().c2,'#9AA7A0'];
  crowd=[];
  for(let i=0;i<520;i++) crowd.push({u:Math.random(),v:Math.random(),c:cols[Math.floor(Math.random()*cols.length)],ph:Math.random()*6.28});
}

/* state */
let phase='menu', score={y:[],c:[]};
let ball={X:0,Y:BR,Z:SPOT,spin:0};
let shot=null, phys=null, keeper=null, kickAt=0, afterAt=0;
let pts=[], dragging=false, trail=null;
let firstAim=true, firstSave=true;

/* keeper */
const IDLE={x:0,y:1.15,a:0,spread:1};
function newKeeper(who){return{who,dove:false,from:IDLE,to:IDLE,t0:0,dur:1,pending:null};}
function diveTo(PX,PY){
  PX=clamp(PX,-4,4); PY=clamp(PY,0.1,2.7);
  let a;
  if(Math.abs(PX)<0.6) a=PX*0.3;
  else{
    const hgt=clamp((PY-0.4)/2.0,0,1);
    a=Math.sign(PX)*(Math.PI/2)*(1-0.45*hgt)*clamp((Math.abs(PX)-0.3)/1.6,0,1);
  }
  const x=clamp(PX-(L/2)*Math.sin(a),-2.1,2.1);
  const y=clamp(PY-(L/2)*Math.cos(a),Math.max(0.3,Math.cos(a)*(L/2)-0.05),1.5);
  return{x,y,a,spread:0};
}
function poseAt(k,t){
  if(!k.dove){
    const sway=reduce?0:Math.sin(t/380)*0.12;
    return{x:sway,y:IDLE.y,a:0,spread:1};
  }
  const u=clamp((t-k.t0)/k.dur,0,1), e=1-Math.pow(1-u,3);
  return{x:lerp(k.from.x,k.to.x,e),y:lerp(k.from.y,k.to.y,e),a:lerp(k.from.a,k.to.a,e),spread:lerp(k.from.spread,k.to.spread,e)};
}
function startDive(k,X,Y,t,dur){k.from=poseAt(k,t);k.dove=true;k.to=diveTo(X,Y);k.t0=t;k.dur=dur;}
function segDist(px,py,ax,ay,bx,by){
  const vx=bx-ax,vy=by-ay,wx=px-ax,wy=py-ay;
  const t=clamp((wx*vx+wy*vy)/(vx*vx+vy*vy||1),0,1);
  return Math.hypot(px-(ax+vx*t),py-(ay+vy*t));
}
function blocks(p,X,Y){
  const ux=Math.sin(p.a)*L/2, uy=Math.cos(p.a)*L/2;
  return segDist(X,Y,p.x-ux,p.y-uy,p.x+ux,p.y+uy)<BODY+BR;
}

/* HUD */
const cnt=a=>a.filter(Boolean).length;
function renderDots(el,arr){
  const n=Math.max(5,arr.length+(arr.length>=5?0:0));
  let h='';
  for(let i=0;i<n;i++){
    const v=arr[i];
    h+=`<span class="dot${v===true?' g':v===false?' m':''}"></span>`;
  }
  el.innerHTML=h;
}
function hud(){
  $('ys').textContent=cnt(score.y); $('cs').textContent=cnt(score.c);
  $('yn').textContent=myTeam.code; $('cn').textContent=opp().code;
  $('yk').style.background=kitBg(myTeam); $('ck').style.background=kitBg(opp());
  $('yd').setAttribute('aria-label',myTeam.name+' kicks'); $('cd').setAttribute('aria-label',opp().name+' kicks');
  renderDots($('yd'),score.y); renderDots($('cd'),score.c);
  const r=score.c.length+1;
  $('round').textContent=r>5?'Sudden death':`Round ${r} of 5`;
  $('role').textContent=(phase==='menu'||phase==='intro'||phase==='aim'||phase==='flight'||(shot&&shot.by==='you'&&phase==='after'))?'You’re shooting':'You’re in goal';
}
let toastTimer;
function toast(text,good){
  const t=$('toast'); t.textContent=text; t.classList.toggle('good',!!good);
  t.classList.remove('show'); void t.offsetWidth; t.classList.add('show');
  clearTimeout(toastTimer); toastTimer=setTimeout(()=>t.classList.remove('show'),1300);
}
function hint(text){const h=$('hint');if(text){h.textContent=text;h.classList.remove('hide');}else h.classList.add('hide');}

/* flow */
function winner(){
  const yg=cnt(score.y),cg=cnt(score.c),ys=score.y.length,cs=score.c.length;
  if(!(ys>=5&&cs>=5)){
    if(yg+(5-ys)<cg) return 'c';
    if(cg+(5-cs)<yg) return 'y';
    return null;
  }
  if(ys===cs&&yg!==cg) return yg>cg?'y':'c';
  return null;
}
function resetBall(){ball={X:0,Y:BR,Z:SPOT,spin:0};shot=null;phys=null;trail=null;}
function nextTurn(){
  const w=winner();
  if(w){finish(w);return;}
  resetBall();
  const yours=score.y.length===score.c.length;
  keeper=newKeeper(yours?'cpu':'you');
  if(yours){
    phase='aim';
    hint(firstAim?'Swipe up from the ball to shoot. Faster goes higher; curve your swipe to bend it.':'Swipe to shoot');
  }else{
    phase='cpuReady'; kickAt=performance.now()+rand(1000,1600);
    hint(firstSave?'Tap the goal where you want to dive. Wait for the kick, or guess early.':'Tap to dive');
  }
  hud();
}
function startMatch(){
  score={y:[],c:[]};
  ['menu','end','intro'].forEach(id=>$(id).hidden=true);
  buildCrowd(); resetBall(); keeper=newKeeper('cpu');
  nextTurn();
}
function showIntro(){
  phase='intro'; hint(''); score={y:[],c:[]}; resetBall(); keeper=newKeeper('cpu'); buildCrowd(); hud();
  $('introStage').textContent=STAGES[stageIdx];
  $('path').innerHTML=STAGES.map((n,i)=>`<li class="${i<stageIdx?'done':i===stageIdx?'now':''}">${n}</li>`).join('');
  $('introA').innerHTML=teamHTML(myTeam); $('introB').innerHTML=teamHTML(opp());
  ['menu','end'].forEach(id=>$(id).hidden=true); $('intro').hidden=false; $('kick').focus();
}
function newTournament(){drawBracket();showIntro();}
function loadRecord(){try{return JSON.parse(localStorage.getItem('wc-shootout-record'))||{titles:0,played:0};}catch(e){return{titles:0,played:0};}}
function saveRecord(r){try{localStorage.setItem('wc-shootout-record',JSON.stringify(r));}catch(e){}}
function showRecord(){
  const r=loadRecord(), el=$('record');
  if(!r.played){el.hidden=true;return;}
  el.hidden=false;
  el.textContent=`World Cups won on this device: ${r.titles} of ${r.played}`;
}
let endAction='next';
function finish(w){
  phase='over'; hint('');
  const yg=cnt(score.y),cg=cnt(score.c), sd=score.y.length>5?' after sudden death':'';
  const o=opp(), stage=STAGES[stageIdx];
  const r=loadRecord();
  if(w==='y'&&stageIdx<3){
    $('endTitle').textContent=`Through to the ${STAGES[stageIdx+1].toLowerCase()}`;
    $('endText').textContent=`${myTeam.name} beat ${o.name} ${yg}–${cg}${sd} in the ${stage.toLowerCase()}.`;
    $('again').textContent='Next match'; endAction='next';
  }else if(w==='y'){
    r.titles++; r.played++; saveRecord(r);
    $('endTitle').textContent='World champions';
    $('endText').textContent=`${myTeam.name} won the final ${yg}–${cg}${sd} against ${o.name}.`;
    $('again').textContent='Play a new World Cup'; endAction='new';
    crowdJump=performance.now()+400;
  }else{
    r.played++; saveRecord(r);
    $('endTitle').textContent='Knocked out';
    $('endText').textContent=`${o.name} won ${cg}–${yg}${sd} in the ${stage.toLowerCase()}.`;
    $('again').textContent=`Try again with ${myTeam.name}`; endAction='retry';
  }
  setTimeout(()=>{$('end').hidden=false;$('again').focus();},400);
}

/* shooting */
function launch(by,Xt,Yt,Cv,T){
  shot={by,Xt,Yt,C:Cv,T,t0:performance.now(),lift:0.12+Math.min(Yt,3)*0.08};
  phase=by==='you'?'flight':'cpuFlight';
  hint('');
}
function shotPos(u){
  const s=shot;
  return{
    X:s.Xt*u+s.C*Math.sin(Math.PI*u),
    Y:BR+(s.Yt-BR)*u+s.lift*Math.sin(Math.PI*u),
    Z:SPOT*(1-u)
  };
}
function playerShoot(){
  if(pts.length<2) return;
  const a=pts[0], b=pts[pts.length-1];
  const dx=b.x-a.x, dy=b.y-a.y;
  if(dy>-25){hint('Swipe upward toward the goal');return;}
  let s=pts[0]; for(const p of pts){if(p.t>=b.t-220){s=p;break;}}
  const dt=Math.max(b.t-s.t,30), len=Math.hypot(b.x-s.x,b.y-s.y);
  const gw=f*GW/CAMZ, vn=(len/dt)*1000/gw;
  const dist=P(0,BR,SPOT).y-P(0,0,0).y;
  const Xt=(dx/(-dy))*dist*CAMZ/f;
  const Yt=clamp((vn-2.0)*0.42,BR,6);
  const chord=Math.hypot(dx,dy);
  let dev=0;
  for(const p of pts){const c=((p.x-a.x)*dy-(p.y-a.y)*dx)/chord;if(Math.abs(c)>Math.abs(dev))dev=c;}
  const Cv=clamp(-dev/chord*5,-2,2);
  const T=clamp(1.0-vn*0.055,0.5,0.95);
  firstAim=false;
  launch('you',Xt,Yt,Cv,T);
  // CPU keeper decides
  const d=D(), k=keeper;
  let tx,ty;
  if(Math.random()<d.guess){tx=Xt+rand(-0.5,0.5);ty=Yt+rand(-0.35,0.35);}
  else if(Math.random()<0.15){tx=0;ty=1.4;}
  else{tx=rand(-3.3,3.3);ty=rand(0.2,2.2);}
  k.pending={X:tx,Y:ty,at:shot.t0+d.react*rand(.8,1.2),dur:d.dive};
}
function cpuKick(){
  const d=D(), k=keeper;
  let Xt,Yt;
  if(Math.random()<d.cpuMiss){
    if(Math.random()<0.6){Xt=(Math.random()<.5?-1:1)*rand(3.95,4.6);Yt=rand(0.3,1.6);}
    else{Xt=rand(-3,3);Yt=rand(2.75,3.3);}
  }else if(k.dove&&Math.random()<d.exploit){
    const side=k.to.x>0.3?1:k.to.x<-0.3?-1:(Math.random()<.5?-1:1);
    Xt=-side*rand(1.6,3.3);Yt=rand(0.2,2.1);
  }else if(Math.random()<0.72){
    Xt=(Math.random()<.5?-1:1)*rand(1.3,3.4);Yt=rand(0.15,2.2);
  }else{
    Xt=rand(-1.2,1.2);Yt=rand(0.2,2.2);
  }
  launch('cpu',Xt,Yt,rand(-0.6,0.6),d.cpuT*rand(.9,1.1));
}
function resolve(X,Y,pose){
  const ax=Math.abs(X), hw=GW/2;
  if(ax>hw+BR+0.05) return 'wide';
  if(Y>GH+BR+0.05) return 'over';
  if(Math.abs(ax-hw)<BR+0.06&&Y<GH) return 'post';
  if(Math.abs(Y-GH)<BR+0.06) return 'bar';
  if(blocks(pose,X,Y)) return 'saved';
  return 'goal';
}
function arrive(now){
  const s=shot, end=shotPos(1), arrival=s.t0+s.T*1000;
  const pose=poseAt(keeper,arrival);
  const out=resolve(end.X,end.Y,pose);
  // exit velocity from the flight curve
  let vx=(s.Xt-s.C*Math.PI)/s.T, vy=((s.Yt-BR)-s.lift*Math.PI)/s.T, vz=-SPOT/s.T;
  let net=false;
  if(out==='goal'){net=true;}
  else if(out==='saved'){vx=(end.X-pose.x)*1.4+rand(-2,2);vy=rand(1,3);vz=rand(3,6);}
  else if(out==='post'){vx=-Math.sign(end.X)*rand(2,4);vy=rand(0,2);vz=rand(2,4);}
  else if(out==='bar'){vx*=0.4;vy=-rand(1,3);vz=rand(1,3);}
  phys={X:end.X,Y:end.Y,Z:0,vx,vy,vz,net};
  const g=out==='goal';
  if(s.by==='you'){
    score.y.push(g);
    if(g) crowdJump=now;
    toast({goal:'Goal!',saved:'Saved',wide:'Wide',over:'Over the bar',post:'Off the post',bar:'Off the crossbar'}[out],g);
  }else{
    score.c.push(g);
    firstSave=false;
    toast(g?`${opp().name} scored`:out==='saved'?'Great save!':`${opp().name} missed`,!g);
  }
  phase='after'; afterAt=now; hud();
}

/* input */
function local(e){const r=cv.getBoundingClientRect();return{x:e.clientX-r.left,y:e.clientY-r.top,t:performance.now()};}
cv.addEventListener('pointerdown',e=>{
  const p=local(e);
  if(phase==='aim'){
    dragging=true; pts=[p]; trail=null;
    try{cv.setPointerCapture(e.pointerId);}catch(_){}
  }else if((phase==='cpuReady'||phase==='cpuFlight')&&!keeper.dove){
    const X=(p.x-cx)*CAMZ/f, Y=CAMH-(p.y-hy)*CAMZ/f;
    startDive(keeper,X,Y,p.t,360); hint('');
  }
});
cv.addEventListener('pointermove',e=>{if(dragging)pts.push(local(e));});
function endDrag(e){
  if(!dragging) return; dragging=false;
  if(e&&e.type==='pointerup') pts.push(local(e));
  trail={pts:pts.slice(),at:performance.now()};
  if(phase==='aim') playerShoot();
}
cv.addEventListener('pointerup',endDrag);
cv.addEventListener('pointercancel',()=>{dragging=false;pts=[];});
window.addEventListener('keydown',e=>{
  if((phase==='cpuReady'||phase==='cpuFlight')&&!keeper.dove){
    const m={ArrowLeft:[-2.8,1.0],ArrowRight:[2.8,1.0],ArrowUp:[0,2.2],ArrowDown:[0,0.5]}[e.key];
    if(m){e.preventDefault();startDive(keeper,m[0],m[1],performance.now(),360);hint('');}
  }
});

/* menu */
document.querySelectorAll('.seg button').forEach(b=>b.addEventListener('click',()=>{
  diff=b.dataset.d;
  document.querySelectorAll('.seg button').forEach(x=>x.setAttribute('aria-checked',x===b?'true':'false'));
}));
$('start').addEventListener('click',newTournament);
$('reroll').addEventListener('click',()=>{let t;do{t=pick(TEAMS);}while(t===myTeam);myTeam=t;drawBracket();buildCrowd();showMenuTeam();hud();});
$('kick').addEventListener('click',startMatch);
$('again').addEventListener('click',()=>{
  if(endAction==='next'){stageIdx++;showIntro();}
  else if(endAction==='retry'){newTournament();}
  else{myTeam=pick(TEAMS);newTournament();}
});
$('change').addEventListener('click',()=>{['end','intro'].forEach(id=>$(id).hidden=true);$('menu').hidden=false;phase='menu';score={y:[],c:[]};drawBracket();buildCrowd();resetBall();keeper=newKeeper('cpu');showMenuTeam();hud();showRecord();});

/* drawing */
function line3(pts3,w){
  ctx.beginPath();
  pts3.forEach((q,i)=>{const p=P(q[0],q[1],q[2]);i?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y);});
  ctx.lineWidth=w; ctx.stroke();
}
function poly3(pts3){
  ctx.beginPath();
  pts3.forEach((q,i)=>{const p=P(q[0],q[1],q[2]);i?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y);});
  ctx.closePath();
}
function drawScene(){
  const boardZ=-9;
  const bTop=P(0,0.95,boardZ).y, bBot=P(0,0,boardZ).y;
  // stands
  ctx.fillStyle=C.stand; ctx.fillRect(0,0,W,bTop);
  ctx.fillStyle=C.stand2;
  const tiers=6, th=bTop/tiers;
  for(let i=1;i<tiers;i+=2) ctx.fillRect(0,i*th,W,th);
  const now=performance.now(), jt=(now-crowdJump)/1000, jump=jt>=0&&jt<1.6&&!reduce?(1-jt/1.6):0;
  for(const d of crowd){
    const y=d.v*bTop*0.96+2, r=1.1+d.v*1.8;
    const off=jump?-Math.abs(Math.sin(now/110+d.ph))*4*jump:0;
    ctx.fillStyle=d.c; ctx.fillRect(d.u*W-r,y-r+off,r*2,r*2);
  }
  // board
  ctx.fillStyle=C.board; ctx.fillRect(0,bTop,W,bBot-bTop+1);
  // pitch stripes
  let i=0;
  for(let z=boardZ;z<13.4;z+=2.2,i++){
    const y1=P(0,0,z).y, y2=P(0,0,Math.min(z+2.2,13.4)).y;
    ctx.fillStyle=i%2?C.pitchA:C.pitchB;
    ctx.fillRect(0,y1,W,(z+2.2>=13.4?H:y2)-y1+1);
  }
  // lines
  const s0=f/CAMZ;
  ctx.strokeStyle=C.chalk; ctx.lineCap='butt';
  const lw=Math.max(1.2,0.1*s0);
  line3([[-40,0,0],[40,0,0]],lw);
  line3([[-9.16,0,0],[-9.16,0,5.5],[9.16,0,5.5],[9.16,0,0]],lw);
  line3([[-20.16,0,0],[-20.16,0,13.2]],lw);
  line3([[20.16,0,0],[20.16,0,13.2]],lw);
  const sp=P(0,0,SPOT);
  ctx.fillStyle='rgba(255,255,255,.6)'; ctx.beginPath(); ctx.ellipse(sp.x,sp.y,0.11*sp.s,0.035*sp.s,0,0,Math.PI*2); ctx.fill();
}
function drawNet(){
  const hw=GW/2, bz=-1.9, bt=2.0, s0=f/CAMZ;
  ctx.fillStyle='rgba(255,255,255,0.07)';
  poly3([[-hw,0,bz],[hw,0,bz],[hw,bt,bz],[-hw,bt,bz]]); ctx.fill();
  ctx.strokeStyle=C.net; ctx.lineCap='butt';
  const nw=Math.max(0.6,0.025*s0);
  for(let x=-hw;x<=hw+0.01;x+=0.45) line3([[x,0,bz],[x,bt,bz],[x,GH,0]],nw);
  for(let y=0.4;y<bt;y+=0.4) line3([[-hw,y,0],[-hw,y,bz],[hw,y,bz],[hw,y,0]],nw);
  for(let z=0;z>=bz;z-=0.475) line3([[-hw,0,z],[-hw,lerp(GH,bt,z/bz),z],[hw,lerp(GH,bt,z/bz),z],[hw,0,z]],nw);
  // frame back
  ctx.strokeStyle=C.post; ctx.globalAlpha=.6;
  line3([[-hw,0,0],[-hw,0,bz],[hw,0,bz],[hw,0,0]],Math.max(1,0.04*s0));
  ctx.globalAlpha=1;
}
function drawPosts(){
  const hw=GW/2, s0=f/CAMZ, w=0.12*s0;
  ctx.strokeStyle='rgba(0,0,0,.18)'; ctx.lineCap='round';
  line3([[-hw,0,-0.08],[hw,0,-0.08]],w*0.6);
  ctx.strokeStyle=C.post;
  line3([[-hw,0,0],[-hw,GH,0],[hw,GH,0],[hw,0,0]],w);
}
function shade(hex,amt){
  const n=parseInt(hex.replace('#',''),16);
  let r=(n>>16)&255,g=(n>>8)&255,b=n&255;
  r=Math.round(r*(1-amt));g=Math.round(g*(1-amt));b=Math.round(b*(1-amt));
  return `rgb(${r},${g},${b})`;
}
function drawKeeper(now){
  if(!keeper) return;
  const p=poseAt(keeper,now), col=keeper.who==='you'?myTeam.c1:opp().c1;
  const ux=Math.sin(p.a), uy=Math.cos(p.a), nx=Math.cos(p.a), ny=-Math.sin(p.a);
  const at=(t,o=0)=>P(p.x+ux*t+nx*o,p.y+uy*t+ny*o,0);
  const s0=f/CAMZ;
  // shadow
  const sh=P(p.x,0,0);
  ctx.fillStyle='rgba(0,0,0,.16)';
  ctx.beginPath(); ctx.ellipse(sh.x,sh.y,(0.5+Math.abs(ux)*0.9)*s0,0.09*s0,0,0,Math.PI*2); ctx.fill();
  ctx.lineCap='round'; ctx.lineJoin='round';
  const dark=shade(col,.28);
  // legs
  ctx.strokeStyle=dark;
  [[-0.12],[0.12]].forEach(([o])=>{const a=at(-0.12,o*0.6),b=at(-L/2+0.08,o);ctx.lineWidth=0.17*s0;ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.stroke();});
  // arms
  const sp=p.spread*0.7;
  ctx.strokeStyle=col; ctx.lineWidth=0.12*s0;
  const hands=[];
  [-1,1].forEach(sd=>{
    const sx=0.17*sd, a=at(0.42,sx);
    const ang=sd*sp, al=0.72;
    const hxw=p.x+ux*0.42+nx*sx + (ux*Math.cos(ang)+nx*Math.sin(ang))*al;
    const hyw=p.y+uy*0.42+ny*sx + (uy*Math.cos(ang)+ny*Math.sin(ang))*al;
    const h=P(hxw,hyw,0); hands.push(h);
    ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(h.x,h.y);ctx.stroke();
  });
  // torso
  const hip=at(-0.12), sh2=at(0.42);
  ctx.strokeStyle=col; ctx.lineWidth=0.4*s0;
  ctx.beginPath();ctx.moveTo(hip.x,hip.y);ctx.lineTo(sh2.x,sh2.y);ctx.stroke();
  // head
  const hd=at(0.7);
  ctx.fillStyle=dark; ctx.beginPath(); ctx.arc(hd.x,hd.y,0.13*s0,0,Math.PI*2); ctx.fill();
  // gloves
  ctx.fillStyle='#fff'; ctx.strokeStyle=dark; ctx.lineWidth=Math.max(1,0.02*s0);
  hands.forEach(h=>{ctx.beginPath();ctx.arc(h.x,h.y,0.085*s0,0,Math.PI*2);ctx.fill();ctx.stroke();});
}
function drawBall(b){
  if(b.Z<-14) return;
  const p=P(b.X,b.Y,b.Z), g=P(b.X,0,b.Z);
  const r=Math.max(2.2,BR*p.s*1.35);
  const fade=b.Z<-4?clamp(1-(-b.Z-4)/8,0,1):1;
  ctx.globalAlpha=fade;
  ctx.fillStyle='rgba(0,0,0,.22)';
  ctx.beginPath(); ctx.ellipse(g.x,g.y,r*1.05,r*0.32,0,0,Math.PI*2); ctx.fill();
  ctx.fillStyle='#fff'; ctx.beginPath(); ctx.arc(p.x,p.y,r,0,Math.PI*2); ctx.fill();
  ctx.strokeStyle='rgba(0,0,0,.25)'; ctx.lineWidth=Math.max(0.8,r*0.08); ctx.stroke();
  if(r>4){
    ctx.fillStyle='#1d2a22';
    for(let k=0;k<3;k++){
      const ang=b.spin+k*2.094;
      const px=p.x+Math.cos(ang)*r*0.5, py=p.y+Math.sin(ang)*r*0.38;
      ctx.beginPath(); ctx.arc(px,py,r*0.2,0,Math.PI*2); ctx.fill();
    }
  }
  ctx.globalAlpha=1;
}
function drawOverlay(now){
  // aim ring
  const bp=P(ball.X,ball.Y,ball.Z), r=BR*bp.s*1.35;
  if(phase==='aim'&&!dragging){
    const pulse=reduce?0.5:(Math.sin(now/260)+1)/2;
    ctx.strokeStyle=C.post; ctx.globalAlpha=0.35+0.35*pulse; ctx.lineWidth=2;
    ctx.beginPath(); ctx.arc(bp.x,bp.y,r*(1.7+0.3*pulse),0,Math.PI*2); ctx.stroke();
    ctx.globalAlpha=1;
  }
  if(phase==='cpuReady'){
    const total=kickAt-(keeper.readyAt||(keeper.readyAt=now));
    const u=clamp(1-(kickAt-now)/Math.max(total,1),0,1);
    ctx.strokeStyle=C.cpu; ctx.lineWidth=3; ctx.lineCap='round';
    ctx.beginPath(); ctx.arc(bp.x,bp.y,r*1.9,-Math.PI/2,-Math.PI/2+u*Math.PI*2); ctx.stroke();
  }
  // swipe trail
  const tp=dragging?{pts,at:now}:trail;
  if(tp&&tp.pts.length>1){
    const age=dragging?0:(now-tp.at)/350;
    if(age<1){
      ctx.strokeStyle='#fff'; ctx.lineCap='round'; ctx.lineJoin='round';
      ctx.globalAlpha=0.7*(1-age); ctx.lineWidth=5;
      ctx.beginPath(); tp.pts.forEach((q,i)=>i?ctx.lineTo(q.x,q.y):ctx.moveTo(q.x,q.y)); ctx.stroke();
      ctx.globalAlpha=1;
    }
  }
}

/* loop */
let last=performance.now();
function frame(now){
  const dt=Math.min((now-last)/1000,0.05); last=now;
  if(keeper&&keeper.pending&&now>=keeper.pending.at){
    const q=keeper.pending; keeper.pending=null; startDive(keeper,q.X,q.Y,q.at,q.dur);
  }
  if(phase==='cpuReady'&&now>=kickAt) cpuKick();
  if((phase==='flight'||phase==='cpuFlight')&&shot){
    const u=(now-shot.t0)/(shot.T*1000);
    if(u>=1) arrive(now);
    else{const q=shotPos(u);ball.X=q.X;ball.Y=q.Y;ball.Z=q.Z;ball.spin+=dt*18;}
  }
  if(phase==='after'&&phys){
    const b=phys;
    b.vy-=9.8*dt; b.X+=b.vx*dt; b.Y+=b.vy*dt; b.Z+=b.vz*dt;
    if(b.Y<BR){b.Y=BR;b.vy=-b.vy*0.45;b.vx*=0.8;b.vz*=0.8;}
    if(b.net){
      if(b.Z<-1.6){b.Z=-1.6;b.vz=0;b.vx*=0.2;}
      b.X=clamp(b.X,-3.5,3.5); if(b.Y>2.1){b.Y=2.1;b.vy=Math.min(b.vy,0);}
    }
    b.Z=Math.min(b.Z,12.6);
    ball.X=b.X;ball.Y=b.Y;ball.Z=b.Z;ball.spin+=dt*Math.hypot(b.vx,b.vz)*1.5;
    if(now-afterAt>1500) nextTurn();
  }
  if(W>0&&H>0){
    ctx.clearRect(0,0,W,H);
    drawScene();
    drawNet();
    if(ball.Z<0) drawBall(ball);
    drawPosts();
    drawKeeper(now);
    if(ball.Z>=0) drawBall(ball);
    drawOverlay(now);
  }
  requestAnimationFrame(frame);
}
drawBracket(); keeper=newKeeper('cpu'); buildCrowd();
resize(); showMenuTeam(); hud(); showRecord();
requestAnimationFrame(frame);
})();
</script>
</body>
</html>
```
