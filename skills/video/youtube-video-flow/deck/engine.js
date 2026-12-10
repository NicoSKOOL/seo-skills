// Deck runtime. Right/Space = next step or slide, Left = back, R = replay slide, F = fullscreen.
// Steps per slide are counted automatically from the highest data-s inside it
// (override with data-steps on the <section>). URL: ?slide=N&step=M jumps straight there.
const stage=document.getElementById("stage");
const slides=[...stage.querySelectorAll(".slide")];
const N=slides.length; let idx=0, step=0;
const pad=n=>String(n).padStart(2,"0");
function maxSteps(el){
  if(el.dataset.steps) return parseInt(el.dataset.steps,10);
  let m=0; el.querySelectorAll("[data-s]").forEach(x=>{m=Math.max(m,parseInt(x.dataset.s,10)||0)});
  return m;
}
/* speaker notes: N opens a pop-up window that follows the deck */
let notesWin=null;
const noteOf=k=>{const n=slides[k]&&slides[k].querySelector(".spk");return n?n.textContent.replace(/^SAY/,""):""};
const chipOf=k=>{const c=slides[k]&&slides[k].querySelector(".topbar .chip");return c?c.textContent:""};
function renderNotes(){
  if(!notesWin||notesWin.closed) return;
  const L="font:600 20px -apple-system,Inter,sans-serif;color:#8a9a90;margin-top:28px;letter-spacing:.08em";
  const nxt=idx<N-1?`<b style="color:#5a7465">${chipOf(idx+1)}:</b> ${noteOf(idx+1)}`:"END";
  notesWin.document.body.innerHTML=`<div style="font:600 18px -apple-system,Inter,sans-serif;color:#5a7465">Slide ${idx+1}/${N} · ${chipOf(idx)} · step ${step}/${maxSteps(slides[idx])}</div>
    <div style="${L}">NOW</div><div style="font:500 32px/1.4 -apple-system,Inter,sans-serif;color:#1d2a23">${noteOf(idx)||"(no note)"}</div>
    <div style="${L}">NEXT SLIDE</div><div style="font:500 24px/1.4 -apple-system,Inter,sans-serif;color:#005232">${nxt}</div>`;
}
function openNotes(){
  notesWin=window.open("","deckNotes","width=900,height=560");
  if(notesWin){notesWin.document.title="Speaker notes";notesWin.document.body.style.cssText="margin:32px;background:#f4f7f5";
    notesWin.addEventListener("keydown",e=>document.dispatchEvent(new KeyboardEvent("keydown",{key:e.key})));renderNotes()}
}
/* effects: [data-type] types its text (ms per letter), [data-count] counts up to its value.
   Both start when their nearest [data-s] ancestor (or themselves) is on, and reset when it isn't. */
const PREVIEW=new URLSearchParams(location.search).has("preview");
if(PREVIEW) document.documentElement.classList.add("preview");
const visible=x=>{const a=x.closest("[data-s]");return !a||a.classList.contains("on")};
function resetFx(el){
  el.querySelectorAll("[data-s]").forEach(x=>x.classList.remove("on"));
  el.querySelectorAll("[data-type],[data-count]").forEach(x=>{clearInterval(x._t);cancelAnimationFrame(x._r);x._run=false;x._done=false});
  void el.offsetWidth;
}
function fx(){
  const el=slides[idx];
  el.querySelectorAll("[data-type]").forEach(x=>{
    if(x._full===undefined) x._full=x.textContent;
    if(!visible(x)){clearInterval(x._t);x._run=false;x._done=false;x.textContent="";x.classList.remove("typing");return}
    if(x._run||x._done) return;
    if(PREVIEW){x.textContent=x._full;x._done=true;return}
    x._run=true;let i=0;x.textContent="";x.classList.add("typing");const sp=parseFloat(x.dataset.type)||35;
    x._t=setInterval(()=>{x.textContent=x._full.slice(0,++i);if(i>=x._full.length){clearInterval(x._t);x._run=false;x._done=true;x.classList.remove("typing")}},sp);
  });
  el.querySelectorAll("[data-count]").forEach(x=>{
    const to=parseFloat(x.dataset.count),dec=(x.dataset.count.split(".")[1]||"").length,pre=x.dataset.pre||"",suf=x.dataset.suf||"";
    if(!visible(x)){cancelAnimationFrame(x._r);x._run=false;x._done=false;x.textContent=pre+(0).toFixed(dec)+suf;return}
    if(x._run||x._done) return;
    if(PREVIEW){x.textContent=pre+to.toFixed(dec)+suf;x._done=true;return}
    x._run=true;const t0=performance.now(),D=parseFloat(x.dataset.dur)||1300;
    const tick=t=>{const k=Math.min(1,(t-t0)/D),e=1-Math.pow(1-k,3);x.textContent=pre+(to*e).toFixed(dec)+suf;
      if(k<1)x._r=requestAnimationFrame(tick);else{x._run=false;x._done=true}};
    x._r=requestAnimationFrame(tick);
  });
}
function paint(){
  slides[idx].querySelectorAll("[data-s]").forEach(x=>x.classList.toggle("on",step>=parseInt(x.dataset.s,10)));
  fx();
  renderNotes();
}
function show(n,atEnd){
  idx=Math.max(0,Math.min(N-1,n));
  slides.forEach((el,k)=>el.classList.toggle("active",k===idx));
  const el=slides[idx]; el.classList.remove("active"); void el.offsetWidth; el.classList.add("active");
  resetFx(el);
  step=atEnd?maxSteps(el):0; paint();
  document.getElementById("bar").style.transform=`scaleX(${(idx+1)/N})`;
  document.getElementById("cur").textContent=pad(idx+1);
}
function next(){ if(step<maxSteps(slides[idx])){step++;paint()} else if(idx<N-1) show(idx+1) }
function prev(){ if(step>0){step--;paint()} else if(idx>0) show(idx-1,true) }
function fit(){const s=Math.min(innerWidth/1280,innerHeight/720);stage.style.transform=`scale(${s})`}
addEventListener("resize",fit);
document.addEventListener("keydown",e=>{
  if(["ArrowRight","ArrowDown"," ","PageDown"].includes(e.key)){e.preventDefault();next()}
  else if(["ArrowLeft","ArrowUp","PageUp"].includes(e.key)){e.preventDefault();prev()}
  else if(e.key.toLowerCase()==="r"){show(idx)}
  else if(e.key.toLowerCase()==="n"){openNotes()}
  else if(e.key.toLowerCase()==="f"){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()}
});
stage.addEventListener("click",e=>{const r=stage.getBoundingClientRect();(e.clientX-r.left<r.width*.3)?prev():next()});
fit();
const p=new URLSearchParams(location.search);
show(p.get("slide")?parseInt(p.get("slide"),10)-1:0);
if(p.get("step")){step=p.get("step")==="all"?maxSteps(slides[idx]):parseInt(p.get("step"),10);paint()}
