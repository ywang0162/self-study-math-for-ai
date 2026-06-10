#!/usr/bin/env python3
"""Build index.html — a self-contained dashboard for the Math-for-AI study system.

Usage:  python3 build_dashboard.py
Re-run after MASTER-TRACKER.md (or any stage file) changes to refresh the
embedded snapshot. If you instead serve the folder over HTTP
(`python3 -m http.server`), the dashboard fetches the live .md files and the
snapshot is only a fallback.
"""
import json
import datetime
from pathlib import Path

ROOT = Path(__file__).parent
FILES = [
    "MASTER-TRACKER.md",
    "stage-1-core-foundations.md",
    "stage-2-ml-math-layer.md",
    "stage-3-classical-ml.md",
    "stage-4-deep-learning.md",
    "stage-5-research-fluency.md",
    "README.md",
]

TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Math for AI — Study Dashboard</title>
<style>
:root{
  --bg:#f6f7fb; --panel:#ffffff; --ink:#1c2233; --muted:#67708a; --line:#e4e7f0;
  --accent:#6366f1; --accent2:#8b5cf6; --gold:#b45309; --gold-bg:#fff7e6;
  --ok:#10b981; --shadow:0 1px 3px rgba(20,24,40,.07),0 8px 24px rgba(20,24,40,.05);
  --code-bg:#eef0f7; --flash:#fde68a; --tint:#fafbff;
}
[data-theme="dark"]{
  --bg:#0f1220; --panel:#181c2e; --ink:#e7eaf6; --muted:#9aa3c0; --line:#2a3050;
  --accent:#818cf8; --accent2:#a78bfa; --gold:#fbbf24; --gold-bg:#2a2410;
  --ok:#34d399; --shadow:0 1px 3px rgba(0,0,0,.4);
  --code-bg:#242a44; --flash:#574a12; --tint:#1a1f33;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
  background:var(--bg);color:var(--ink);font-size:15.5px;line-height:1.55}
#app{display:flex;min-height:100vh}
/* ---------- sidebar ---------- */
#side{width:248px;flex:0 0 248px;background:var(--panel);border-right:1px solid var(--line);
  padding:18px 14px;position:sticky;top:0;height:100vh;overflow-y:auto;display:flex;flex-direction:column;gap:6px}
.brand{font-weight:800;font-size:18px;letter-spacing:.2px;margin:2px 6px 10px;
  background:linear-gradient(90deg,var(--accent),var(--accent2));-webkit-background-clip:text;background-clip:text;color:transparent}
.navbtn{display:flex;align-items:center;gap:9px;width:100%;text-align:left;border:0;background:none;color:var(--ink);
  padding:9px 10px;border-radius:9px;cursor:pointer;font-size:14.5px;font-family:inherit;text-decoration:none}
.navbtn:hover{background:var(--bg)}
.navbtn.active{background:var(--accent);color:#fff}
.navbtn .mini{margin-left:auto;font-size:11.5px;color:inherit;opacity:.75}
.nav-sec{font-size:11px;text-transform:uppercase;letter-spacing:.12em;color:var(--muted);margin:12px 8px 2px}
.jump{display:flex;gap:6px;margin:6px 2px}
.jump input{flex:1;min-width:0;padding:8px 10px;border:1px solid var(--line);border-radius:9px;background:var(--bg);
  color:var(--ink);font:inherit;font-size:14px}
.jump button{padding:8px 11px;border:0;border-radius:9px;background:var(--accent);color:#fff;cursor:pointer;font:inherit;font-size:14px}
.side-foot{margin-top:auto;font-size:11.5px;color:var(--muted);padding:10px 8px;border-top:1px solid var(--line)}
.side-foot b{color:var(--ink)}
#themeBtn{border:1px solid var(--line);background:var(--bg);color:var(--ink);border-radius:9px;
  padding:7px 10px;cursor:pointer;font:inherit;font-size:13px;width:100%;margin-bottom:8px}
/* ---------- main ---------- */
#main{flex:1;min-width:0;padding:28px clamp(16px,4vw,48px) 80px}
.pagewrap{max-width:980px;margin:0 auto}
.crumb{font-size:12.5px;color:var(--muted);margin-bottom:6px;text-transform:uppercase;letter-spacing:.1em}
h1.pgtitle{margin:0 0 8px;font-size:28px;letter-spacing:-.3px}
/* ---------- generic markdown ---------- */
.md h1{font-size:24px;margin:38px 0 10px;padding-top:18px;border-top:2px solid var(--line);letter-spacing:-.3px}
.md h1:first-child{border-top:0;margin-top:4px;padding-top:0}
.md h2{font-size:20px;margin:30px 0 8px}
.md h3{font-size:17px;margin:26px 0 6px}
.md h4{font-size:15.5px;margin:20px 0 6px}
.md p{margin:8px 0}
.md ul,.md ol{margin:8px 0;padding-left:26px}
.md li{margin:3px 0}
.md blockquote{margin:12px 0;padding:10px 16px;border-left:4px solid var(--accent2);
  background:var(--panel);border-radius:0 10px 10px 0;color:var(--muted)}
.md blockquote p{margin:4px 0}
.md blockquote.glance{background:var(--tint);border:1px solid var(--line);border-left:4px solid var(--accent2);
  border-radius:12px;color:var(--ink);padding:12px 16px}
.md blockquote.glance p{margin:5px 0;font-size:14px}
.md code{background:var(--code-bg);padding:1.5px 6px;border-radius:6px;font-size:.92em;
  font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
.md pre{background:var(--code-bg);padding:12px 14px;border-radius:10px;overflow-x:auto;font-size:13px;
  font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;line-height:1.5}
.md pre code{background:none;padding:0}
.md hr{border:0;border-top:1px solid var(--line);margin:26px 0}
.md table{border-collapse:collapse;width:100%;margin:12px 0;font-size:14px;background:var(--panel);
  border-radius:10px;overflow:hidden;box-shadow:var(--shadow)}
.md th{background:var(--code-bg);text-align:left;padding:8px 12px;font-size:12.5px;text-transform:uppercase;letter-spacing:.05em}
.md td{padding:8px 12px;border-top:1px solid var(--line);vertical-align:top}
.md a{color:var(--accent);text-decoration:none;border-bottom:1px dotted var(--accent)}
.md a:hover{border-bottom-style:solid}
/* answer keys (but NOT week accordions) */
.md details:not(.wk){margin:10px 0 4px;border:1px solid var(--line);border-left:4px solid var(--gold);
  border-radius:10px;background:var(--gold-bg);padding:0 14px}
.md details:not(.wk)>summary{cursor:pointer;padding:9px 0;font-weight:600;color:var(--gold);list-style:none;outline:none}
.md details:not(.wk)>summary::-webkit-details-marker{display:none}
.md details:not(.wk)>summary::before{content:"🔑 ";font-size:.95em}
.md details:not(.wk)>summary::after{content:"  ▸ click to reveal";font-weight:400;font-size:12px;opacity:.7}
.md details:not(.wk)[open]>summary::after{content:"  ▾ shown"}
.md details:not(.wk)>*:last-child{margin-bottom:12px}
.task{list-style:none;margin-left:-22px;display:flex;gap:9px;align-items:baseline}
.cb{display:inline-block;width:17px;height:17px;border-radius:5px;border:2px solid var(--muted);background:transparent;
  flex:0 0 17px;position:relative;top:3px}
.cb.done{background:var(--ok);border-color:var(--ok)}
.cb.done::after{content:"✓";color:#fff;font-size:12px;position:absolute;left:2.5px;top:-3px;font-weight:700}
.taskcb{cursor:pointer;padding:0}
.taskcb:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.task.donetxt{color:var(--muted);text-decoration:line-through}
/* ---------- stage structure ---------- */
.partbar{margin:36px 0 12px;padding:16px 20px;border-radius:14px;color:#fff;
  background:linear-gradient(110deg,var(--pc),var(--pc2));box-shadow:var(--shadow)}
.partbar .pttl{font-weight:800;letter-spacing:.08em;font-size:15px}
.partbar .pdesc{font-size:13px;opacity:.92;margin-top:4px;font-weight:400}
details.wk{border:1px solid var(--line);border-radius:16px;margin:14px 0;background:var(--panel);box-shadow:var(--shadow)}
details.wk>summary{display:flex;align-items:center;gap:14px;padding:14px 16px;cursor:pointer;list-style:none;outline:none}
details.wk>summary::-webkit-details-marker{display:none}
.wkno{flex:0 0 auto;min-width:46px;height:46px;border-radius:13px;background:var(--pc,var(--accent));color:#fff;
  display:flex;align-items:center;justify-content:center;font-weight:800;font-size:15px;padding:0 6px}
.wkhead{min-width:0}
.wkt{font-weight:700;font-size:16px;line-height:1.3}
.wkm{font-size:12.5px;color:var(--muted);margin-top:3px;line-height:1.4}
.chev{margin-left:auto;color:var(--muted);transition:transform .18s;flex:0 0 auto;font-size:13px}
details.wk[open]>summary .chev{transform:rotate(180deg)}
details.wk[open]>summary{border-bottom:1px solid var(--line)}
.wkbody{padding:8px 18px 18px;background:var(--bg);border-radius:0 0 16px 16px}
/* day cards */
.daycard{background:var(--panel);border:1px solid var(--line);border-radius:14px;margin:14px 0;
  padding:14px 16px 12px;box-shadow:var(--shadow)}
.daycard>header{display:flex;align-items:center;gap:10px;margin-bottom:10px;flex-wrap:wrap}
.daynum{background:var(--pc,var(--accent));color:#fff;font-weight:800;font-size:12.5px;border-radius:8px;padding:4px 9px;flex:0 0 auto}
.daycard>header h3{margin:0;font-size:16.5px;line-height:1.3}
.daycard.labday{border-left:4px solid var(--gold)}
.daycard.gateday{border:2px solid var(--gold)}
.daydonebtn{margin-left:auto;border:1px solid var(--line);background:var(--bg);color:var(--muted);border-radius:9px;
  padding:5px 10px;cursor:pointer;font:inherit;font-size:12.5px}
.daydonebtn:hover{color:var(--accent);border-color:var(--accent)}
.daydonebtn.saved{background:var(--ok);border-color:var(--ok);color:#fff}
.badge{display:inline-block;font-size:10.5px;padding:2.5px 9px;border-radius:99px;font-weight:700;letter-spacing:.04em}
.badge.cpbadge{background:var(--gold-bg);color:var(--gold)}
.badge.gatebadge{background:var(--gold);color:#fff}
.badge.gate-open{background:var(--code-bg);color:var(--muted)}
.badge.gate-done{background:var(--ok);color:#fff}
.badge.now{background:var(--accent);color:#fff}
.blk{border:1px solid var(--line);border-left:4px solid var(--bc);border-radius:10px;background:var(--tint);
  margin:10px 0;padding:9px 14px}
.blk .blab{font-size:10.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--bc);margin-bottom:3px}
.blk p{margin:5px 0}
.blk ol,.blk ul{margin:6px 0}
.miscblk{margin:10px 2px}
.review-strip{display:flex;align-items:center;gap:7px;flex-wrap:wrap;margin-top:12px;padding-top:10px;border-top:1px dashed var(--line)}
.review-strip .rlab{font-size:10.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.rchip{font-size:12px;padding:3.5px 11px;border-radius:99px;background:var(--code-bg);cursor:pointer;
  border:1px solid var(--line);color:var(--ink)}
.rchip:hover{color:var(--accent);border-color:var(--accent)}
.rchip.plain{cursor:default;color:var(--muted)}
.rchip.plain:hover{border-color:var(--line)}
/* outline stage cards */
.owk{background:var(--panel);border:1px solid var(--line);border-radius:14px;margin:14px 0;
  padding:14px 18px;box-shadow:var(--shadow)}
.owk>header{display:flex;align-items:center;gap:11px;margin-bottom:6px}
.owk>header h3{margin:0;font-size:16px}
.gatecard{border:2px solid var(--gold);background:var(--gold-bg);border-radius:14px;margin:22px 0;padding:14px 18px}
.gatecard>header{display:flex;align-items:center;gap:10px;margin-bottom:6px}
.gatecard>header h3{margin:0;font-size:17px;color:var(--gold)}
strong.dlab{color:var(--ok)}
strong.clab{color:var(--accent2)}
mark.flash{background:var(--flash)}
/* toc + controls */
.toc{position:sticky;top:0;background:var(--bg);padding:10px 0;z-index:5;display:flex;flex-wrap:nowrap;gap:6px;
  overflow-x:auto;scrollbar-width:thin;border-bottom:1px solid var(--line);margin-bottom:10px}
.toc a{font-size:12.5px;padding:5px 11px;border-radius:99px;background:var(--panel);border:1px solid var(--line);
  color:var(--muted);text-decoration:none;white-space:nowrap;cursor:pointer;flex:0 0 auto}
.toc a:hover{color:var(--accent);border-color:var(--accent)}
.toc a.wkchip{border-left:3px solid var(--pc)}
.ctrlrow{display:flex;gap:8px;margin:4px 0 12px}
.ctrlrow button{font:inherit;font-size:12.5px;padding:5px 12px;border-radius:8px;border:1px solid var(--line);
  background:var(--panel);color:var(--muted);cursor:pointer}
.ctrlrow button:hover{color:var(--accent);border-color:var(--accent)}
/* overview */
.hero{background:linear-gradient(120deg,var(--accent),var(--accent2));border-radius:18px;color:#fff;
  padding:24px 26px;box-shadow:var(--shadow);margin-bottom:20px}
.hero h2{margin:0 0 4px;font-size:22px}
.hero .sub{opacity:.85;font-size:14px;margin-bottom:14px}
.bigbar{height:14px;border-radius:99px;background:rgba(255,255,255,.25);overflow:hidden}
.bigbar>div{height:100%;background:#fff;border-radius:99px;min-width:6px}
.hero .stats{display:flex;gap:26px;margin-top:12px;flex-wrap:wrap;font-size:13.5px}
.hero .stats b{font-size:19px;display:block}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(265px,1fr));gap:14px;margin:18px 0}
.card{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:16px;box-shadow:var(--shadow)}
.card h3{margin:0 0 4px;font-size:15.5px}
.card .sub{color:var(--muted);font-size:13px}
.stagecard{display:flex;gap:14px;align-items:center;cursor:pointer;transition:transform .12s}
.stagecard:hover{transform:translateY(-2px)}
.nextcard{display:flex;justify-content:space-between;align-items:center;gap:14px;flex-wrap:wrap;
  border-left:5px solid var(--accent)}
.nextcard .go{background:var(--accent);color:#fff;border:0;border-radius:10px;padding:10px 18px;
  font:inherit;font-weight:600;cursor:pointer}
.localcard header{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:12px}
.localcard h3{font-size:17px;margin:0}
.localgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(145px,1fr));gap:10px;margin:10px 0}
.localfield{display:flex;flex-direction:column;gap:4px;color:var(--muted);font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.05em}
.localfield input,.localfield textarea{width:100%;border:1px solid var(--line);border-radius:9px;background:var(--bg);color:var(--ink);
  padding:9px 10px;font:inherit;font-size:14px;text-transform:none;letter-spacing:0;font-weight:400}
.localfield textarea{min-height:68px;resize:vertical}
.localactions{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}
.localactions button{border:1px solid var(--line);border-radius:9px;background:var(--panel);color:var(--ink);padding:8px 12px;
  cursor:pointer;font:inherit;font-size:13px}
.localactions .primary{background:var(--accent);border-color:var(--accent);color:#fff;font-weight:700}
.localactions .danger{color:#b91c1c}
.localhint{color:var(--muted);font-size:12.5px;margin-top:8px}
.localhint b{color:var(--ink)}
.section-h{font-size:13px;text-transform:uppercase;letter-spacing:.12em;color:var(--muted);margin:26px 0 10px}
.chartwrap{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:16px;box-shadow:var(--shadow)}
.empty{color:var(--muted);font-size:13.5px;font-style:italic}
.logtable{width:100%;border-collapse:collapse;font-size:13.5px}
.logtable th{text-align:left;color:var(--muted);font-size:11.5px;text-transform:uppercase;letter-spacing:.06em;
  padding:6px 10px;border-bottom:1px solid var(--line)}
.logtable td{padding:7px 10px;border-bottom:1px solid var(--line)}
.srcpill{display:inline-block;padding:1px 8px;border-radius:99px;font-size:10.5px;font-weight:700;letter-spacing:.05em}
.srcpill.live{background:var(--ok);color:#fff}
.srcpill.snap{background:var(--code-bg);color:var(--muted)}
@media (max-width:840px){
  #app{flex-direction:column}
  #side{width:100%;height:auto;position:static;flex-direction:column}
  #main{padding:18px 12px 60px}
  .wkbody{padding:6px 10px 12px}
}
@media print{#side{display:none}#main{padding:0}details.wk{break-inside:avoid}}
</style>
</head>
<body>
<div id="app">
  <aside id="side">
    <div class="brand">∑ Math for AI</div>
    <button id="themeBtn">◐ Toggle theme</button>
    <div class="jump">
      <input id="jumpIn" placeholder="Jump: 3.2" aria-label="Jump to day, e.g. 3.2">
      <button id="jumpBtn">Go</button>
    </div>
    <nav id="nav"></nav>
    <div class="side-foot" id="foot"></div>
  </aside>
  <main id="main"><div class="pagewrap" id="page"></div></main>
</div>

<script type="application/json" id="data">__DATA_JSON__</script>
<script>
"use strict";
const EMBED = JSON.parse(document.getElementById('data').textContent);
const STAGE_META = {
  1:{id:'stage-1',file:'stage-1-core-foundations.md',name:'Core Foundations',color:'#6366f1'},
  2:{id:'stage-2',file:'stage-2-ml-math-layer.md',name:'ML Math Layer',color:'#0ea5e9'},
  3:{id:'stage-3',file:'stage-3-classical-ml.md',name:'Classical ML',color:'#10b981'},
  4:{id:'stage-4',file:'stage-4-deep-learning.md',name:'Deep Learning',color:'#f59e0b'},
  5:{id:'stage-5',file:'stage-5-research-fluency.md',name:'Research Fluency',color:'#ef4444'}
};
const PART_COLORS = [['#6366f1','#8b5cf6'],['#0d9488','#10b981'],['#db2777','#ec4899'],['#d97706','#f59e0b']];
const FILE2PAGE = {
  'MASTER-TRACKER.md':'tracker','README.md':'about',
  'stage-1-core-foundations.md':'stage-1','stage-2-ml-math-layer.md':'stage-2',
  'stage-3-classical-ml.md':'stage-3','stage-4-deep-learning.md':'stage-4',
  'stage-5-research-fluency.md':'stage-5'
};
let FILES = EMBED.files, LIVE = false;
const LOCAL_KEY = 'mfa-local-progress-v1';
let LOCAL = loadLocalProgress();

/* ---------------- local Android/browser progress ---------------- */
function blankLocalProgress(){ return {sessions:[], tasks:{}, draftDay:''}; }
function loadLocalProgress(){
  try{
    const raw = localStorage.getItem(LOCAL_KEY);
    const parsed = raw ? JSON.parse(raw) : {};
    return normalizeLocalProgress(parsed);
  }catch(e){ return blankLocalProgress(); }
}
function normalizeLocalProgress(p){
  const clean = blankLocalProgress();
  if (p && Array.isArray(p.sessions)){
    clean.sessions = p.sessions.map(function(s){
      return {
        date:String(s.date||''), day:String(s.day||''), review:String(s.review||''),
        daily:String(s.daily||''), checkpoint:String(s.checkpoint||''), notes:String(s.notes||''),
        updatedAt:String(s.updatedAt||'')
      };
    }).filter(function(s){ return s.day.trim() || s.notes.trim(); });
  }
  if (p && p.tasks && typeof p.tasks==='object'){
    Object.keys(p.tasks).forEach(function(k){ clean.tasks[k] = !!p.tasks[k]; });
  }
  if (p && p.draftDay) clean.draftDay = String(p.draftDay);
  return clean;
}
function saveLocalProgress(){
  try{ localStorage.setItem(LOCAL_KEY, JSON.stringify(LOCAL)); return true; }
  catch(e){ alert('Could not save progress. Chrome site storage may be disabled or full.'); return false; }
}
function todayISO(){
  const d = new Date();
  const z = function(n){return String(n).padStart(2,'0');};
  return d.getFullYear()+'-'+z(d.getMonth()+1)+'-'+z(d.getDate());
}
function normalizeDay(v){
  const m = String(v||'').trim().match(/(?:day\s*)?(\d+)[.\s,-](\d+)/i);
  return m ? (+m[1])+'.'+(+m[2]) : String(v||'').trim();
}
function taskKey(text){
  const clean = String(text||'').replace(/\[([^\]]+)\]\([^)]+\)/g,'$1').replace(/[*`_]/g,'')
    .replace(/\s+/g,' ').trim().toLowerCase();
  let h = 5381;
  for (let i=0;i<clean.length;i++) h = ((h<<5)+h) ^ clean.charCodeAt(i);
  return (h>>>0).toString(36)+'-'+clean.replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'').slice(0,44);
}
function localTaskDone(text, fallback){
  const key = taskKey(text);
  return Object.prototype.hasOwnProperty.call(LOCAL.tasks,key) ? LOCAL.tasks[key] : fallback;
}
function isSessionLogged(day){
  const norm = normalizeDay(day);
  return LOCAL.sessions.some(function(s){ return normalizeDay(s.day)===norm; });
}
function localSessionFor(day){
  const norm = normalizeDay(day);
  return LOCAL.sessions.find(function(s){ return normalizeDay(s.day)===norm; }) || null;
}
function localLogRows(){
  return LOCAL.sessions.map(function(s){
    return [s.date, normalizeDay(s.day), s.review, s.daily, s.checkpoint, s.notes];
  });
}
function mergeLocalProgress(tr){
  Object.keys(tr.stages).forEach(function(n){
    tr.stages[n].items.forEach(function(it){ it.done = localTaskDone(it.text, it.done); });
  });
  localLogRows().forEach(function(r){ tr.log.push(r); });
  LOCAL.sessions.forEach(function(s){
    if (!/\d/.test(s.checkpoint||'')) return;
    const dm = normalizeDay(s.day).match(/^(\d+)\.(\d+)$/);
    if (!dm || +dm[2]!==5) return;
    const score = s.checkpoint;
    const pass = parseFloat(score)>=7 ? 'yes' : 'no';
    tr.cps.push(['S1-W'+dm[1], s.date, score, pass, pass==='yes'?'no':'yes']);
  });
  tr.localSessions = LOCAL.sessions.length;
  tr.localTaskOverrides = Object.keys(LOCAL.tasks).length;
  return tr;
}
function getTracker(){
  return mergeLocalProgress(parseTracker(FILES['MASTER-TRACKER.md']||''));
}

/* ---------------- markdown ---------------- */
function esc(s){s=String(s==null?'':s);return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
function attr(s){return esc(s).replace(/"/g,'&quot;');}
function inline(s){
  s = esc(s);
  s = s.replace(/`([^`]+)`/g, function(m,c){return '<code>'+c+'</code>';});
  s = s.replace(/\*\*([^*]+)\*\*/g,'<strong>$1</strong>');
  s = s.replace(/(^|[^*\w])\*([^*\n]+)\*(?!\*)/g,'$1<em>$2</em>');
  s = s.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, function(m,t,h){
    if (FILE2PAGE[h]) return '<a href="#'+FILE2PAGE[h]+'">'+t+'</a>';
    if (/^https?:/.test(h)) return '<a href="'+h+'" target="_blank" rel="noopener">'+t+'</a>';
    return '<a href="'+h+'">'+t+'</a>';
  });
  return s;
}
function slug(s){
  return s.toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'').slice(0,60)||'sec';
}
function mdToHtml(md){
  const lines = md.split('\n');
  const out = [];
  const toc = [];
  let i=0, ul=false, ol=false;
  function close(){ if(ul){out.push('</ul>');ul=false;} if(ol){out.push('</ol>');ol=false;} }
  while(i<lines.length){
    const raw = lines[i];
    const line = raw.replace(/\s+$/,'');
    const t = line.trim();
    if (/^<\/?(details|summary)/.test(t)){ close(); out.push(t); i++; continue; }
    // fenced code
    if (/^```/.test(t)){
      close(); const buf=[]; i++;
      while(i<lines.length && !/^```/.test(lines[i].trim())){ buf.push(lines[i]); i++; }
      i++;
      out.push('<pre><code>'+esc(buf.join('\n'))+'</code></pre>');
      continue;
    }
    const hm = line.match(/^(#{1,4})\s+(.*)$/);
    if (hm){
      close();
      const lvl = hm[1].length, txt = hm[2];
      let id;
      const dm = txt.match(/^Day (\d+)\.(\d+)/);
      const wm = txt.match(/^Week (\d+)/);
      if (dm) id = 'day-'+dm[1]+'-'+dm[2];
      else if (wm) id = 'week-'+wm[1];
      else id = slug(txt);
      out.push('<h'+lvl+' id="'+id+'">'+inline(txt)+'</h'+lvl+'>');
      if (lvl<=2 || wm || /^W\d+\s/.test(txt) || /Gate/i.test(txt)) toc.push({id:id, txt:txt, lvl:lvl});
      i++; continue;
    }
    if (/^---+$/.test(t)){ close(); out.push('<hr>'); i++; continue; }
    if (t.startsWith('>')){
      close(); const buf=[];
      while(i<lines.length && lines[i].trim().startsWith('>')){
        buf.push(lines[i].trim().replace(/^>\s?/,'')); i++;
      }
      const cls = (buf[0]||'').indexOf('📍')>=0 ? ' class="glance"' : '';
      out.push('<blockquote'+cls+'>'+buf.map(function(b){return b?('<p>'+inline(b)+'</p>'):'';}).join('')+'</blockquote>');
      continue;
    }
    if (t.startsWith('|') && i+1<lines.length && /^\|[\s:|-]+\|?\s*$/.test(lines[i+1].trim())){
      close();
      const cells = function(s){ return s.replace(/^\||\|$/g,'').split('|').map(function(c){return c.trim();}); };
      const head = cells(t); i+=2;
      const rows=[];
      while(i<lines.length && lines[i].trim().startsWith('|')){ rows.push(cells(lines[i].trim())); i++; }
      let h='<table><thead><tr>'+head.map(function(c){return '<th>'+inline(c)+'</th>';}).join('')+'</tr></thead><tbody>';
      h+=rows.map(function(r){return '<tr>'+r.map(function(c){return '<td>'+inline(c)+'</td>';}).join('')+'</tr>';}).join('');
      out.push(h+'</tbody></table>');
      continue;
    }
    let m = line.match(/^\s*-\s+(.*)$/);
    if (m){
      if(ol){out.push('</ol>');ol=false;}
      if(!ul){out.push('<ul>');ul=true;}
      const task = m[1].match(/^\[( |x|X)\]\s+(.*)$/);
      if (task){
        const rawDone = task[1] !== ' ';
        const key = taskKey(task[2]);
        const done = localTaskDone(task[2], rawDone);
        out.push('<li class="task'+(done?' donetxt':'')+'"><button type="button" class="cb taskcb'+(done?' done':'')+'" data-task-key="'+attr(key)+'" data-task-default="'+(rawDone?'1':'0')+'" aria-label="Toggle progress"></button><span>'+inline(task[2])+'</span></li>');
      } else out.push('<li>'+inline(m[1])+'</li>');
      i++; continue;
    }
    m = line.match(/^\s*(\d+)\.\s+(.*)$/);
    if (m){
      if(ul){out.push('</ul>');ul=false;}
      if(!ol){out.push('<ol>');ol=true;}
      out.push('<li value="'+m[1]+'">'+inline(m[2])+'</li>');
      i++; continue;
    }
    if (t===''){ close(); i++; continue; }
    close(); out.push('<p>'+inline(line)+'</p>'); i++;
  }
  close();
  return {html: out.join('\n'), toc: toc};
}

/* ---------------- tracker parsing ---------------- */
function parseTableAfter(md, heading){
  const lines = md.split('\n');
  let idx = lines.findIndex(function(l){return l.trim()===heading;});
  if (idx<0) return [];
  let i=idx+1;
  while(i<lines.length && !lines[i].trim().startsWith('|')){
    if (/^#{1,2}\s/.test(lines[i])) return [];
    i++;
  }
  if (i>=lines.length) return [];
  const cells = function(s){return s.replace(/^\||\|$/g,'').split('|').map(function(c){return c.trim();});};
  const head = cells(lines[i].trim()); i++;
  if (i<lines.length && /^\|[\s:|-]+\|?\s*$/.test(lines[i].trim())) i++;
  const rows=[];
  while(i<lines.length && lines[i].trim().startsWith('|')){ rows.push(cells(lines[i].trim())); i++; }
  return rows;
}
function parseTracker(md){
  const stages={};
  let cur=null;
  md.split('\n').forEach(function(ln){
    const h = ln.match(/^## Stage (\d) milestones/);
    if (h){ cur = stages[+h[1]] = {items:[]}; return; }
    if (/^## /.test(ln)) { cur=null; return; }
    if (cur){
      const m = ln.match(/^- \[( |x|X)\]\s+(.*)$/);
      if (m) cur.items.push({done:m[1]!==' ', text:m[2], gate:/GATE/.test(m[2])});
    }
  });
  return {
    stages: stages,
    log: parseTableAfter(md,'## Progress log'),
    cps: parseTableAfter(md,'## Checkpoint scores'),
    gates: parseTableAfter(md,'## Gate record')
  };
}
function stageStats(tr,n){
  const s = tr.stages[n];
  if (!s) return {done:0,total:0,pct:0,gateDone:false,weeksTotal:0,weeksDone:0};
  const weeks = s.items.filter(function(it){return !it.gate;});
  const gate = s.items.find(function(it){return it.gate;});
  const done = s.items.filter(function(it){return it.done;}).length;
  return {
    done:done, total:s.items.length,
    pct: s.items.length? Math.round(100*done/s.items.length) : 0,
    weeksDone: weeks.filter(function(w){return w.done;}).length,
    weeksTotal: weeks.length,
    gateDone: !!(gate&&gate.done)
  };
}
function realLogRows(tr){
  return tr.log.filter(function(r){ return !/example/i.test(r.join(' ')) && r.some(function(c){return c && !/^[-—_\s]*$/.test(c);}); });
}
function nextUp(tr){
  const rows = realLogRows(tr);
  let w=1,d=1;
  if (rows.length){
    const last = rows[rows.length-1];
    const m = (last[1]||'').match(/(\d+)\.(\d+)/);
    if (m){ w=+m[1]; d=+m[2]+1; if (d>5){d=1;w++;} }
  }
  if (w>12) return {label:'Stage 1 gate passed?', title:'Expand Stage 2 to full daily detail', id:null};
  const md = FILES['stage-1-core-foundations.md']||'';
  const re = new RegExp('^### Day '+w+'\\.'+d+' — (.*)$','m');
  const tm = md.match(re);
  return {label:'Day '+w+'.'+d, title: tm? tm[1] : '', id:'day-'+w+'-'+d, page:'stage-1', w:w, d:d};
}

/* ---------------- stage page: detailed (per-day) ---------------- */
function splitTop(md){
  const lines = md.split('\n');
  const secs=[]; const pre=[]; let cur=null;
  for (let k=0;k<lines.length;k++){
    const ln = lines[k];
    let m = ln.match(/^# PART (\S+) · (.+)$/);
    if (m){ cur={kind:'part', roman:m[1], title:m[2], lines:[]}; secs.push(cur); continue; }
    m = ln.match(/^# Week (\d+) — (.+)$/);
    if (m){ cur={kind:'week', num:+m[1], title:m[2], lines:[]}; secs.push(cur); continue; }
    if (cur) cur.lines.push(ln); else pre.push(ln);
  }
  return {pre:pre, secs:secs};
}
function splitDays(lines){
  const pre=[]; const days=[]; let cur=null;
  for (let k=0;k<lines.length;k++){
    const ln = lines[k];
    const m = ln.match(/^### Day (\d+)\.(\d+) — (.+)$/);
    if (m){ cur={w:+m[1], d:+m[2], title:m[3], lines:[]}; days.push(cur); continue; }
    if (cur) cur.lines.push(ln); else pre.push(ln);
  }
  return {pre:pre, days:days};
}
function trimLines(arr){
  const a = arr.slice();
  while(a.length && (a[0].trim()===''||/^---+$/.test(a[0].trim()))) a.shift();
  while(a.length && (a[a.length-1].trim()===''||/^---+$/.test(a[a.length-1].trim()))) a.pop();
  return a;
}
function dayBlocks(lines){
  const blocks=[]; let cur={type:'misc',label:'',lines:[]}; blocks.push(cur);
  for (let k=0;k<lines.length;k++){
    const ln = lines[k];
    let m;
    if ((m=ln.match(/^\*\*Resource:\*\*\s*(.*)$/))){ cur={type:'resource',label:'Resource',lines: m[1]?[m[1]]:[]}; blocks.push(cur); continue; }
    if ((m=ln.match(/^\*\*(Do[^:*]*):\*\*\s*(.*)$/))){ cur={type:'do',label:m[1],lines: m[2]?[m[2]]:[]}; blocks.push(cur); continue; }
    if ((m=ln.match(/^\*\*Quiz[^*]*\*\*\s*$/))){ cur={type:'quiz',label:'Daily quiz · attempt first, then the key',lines:[]}; blocks.push(cur); continue; }
    if ((m=ln.match(/^\*\*(Checkpoint quiz[^:*]*):?\*\*\s*(.*)$/))){ cur={type:'checkpoint',label:m[1]+' · pass ≥ 7/10 · log in tracker',lines: m[2]?[m[2]]:[]}; blocks.push(cur); continue; }
    if ((m=ln.match(/^\*\*Review \(10 min\):\*\*\s*(.*)$/))){ cur={type:'review',label:'Review',lines:[m[1]]}; blocks.push(cur); continue; }
    cur.lines.push(ln);
  }
  return blocks.filter(function(b){ return b.type!=='misc' || b.lines.join('').trim()!==''; });
}
const BLK_META = {resource:['📖','#3b82f6'], do:['✏️','#10b981'], quiz:['❓','#8b5cf6'], checkpoint:['🏁','#d97706']};
function renderDay(day, color){
  const id='day-'+day.w+'-'+day.d;
  const dayCode=day.w+'.'+day.d;
  const isGate=/GATE/.test(day.title);
  const isLab=/Lab \+ Checkpoint/.test(day.title);
  const logged=isSessionLogged(dayCode);
  let h='<section class="daycard'+(isGate?' gateday':(isLab?' labday':''))+'" id="'+id+'" style="--pc:'+color+'">';
  h+='<header><span class="daynum">Day '+day.w+'.'+day.d+'</span><h3>'+inline(day.title)+'</h3>'
    +(isLab?'<span class="badge cpbadge">lab + weekly checkpoint</span>':'')
    +(isGate?'<span class="badge gatebadge">🚪 stage gate</span>':'')
    +'<button type="button" class="daydonebtn'+(logged?' saved':'')+'" onclick="quickCompleteDay(\''+dayCode+'\')">'+(logged?'Edit local log':'Mark done')+'</button></header>';
  const blocks = dayBlocks(day.lines);
  blocks.forEach(function(b){
    if (b.type==='review'){
      const txt = b.lines.join(' ').trim();
      const chips = txt.split('·').map(function(c){
        c=c.trim(); if(!c) return '';
        const dm=c.match(/D(\d+)\.(\d+)/);
        if (dm) return '<span class="rchip" onclick="jumpDay('+dm[1]+','+dm[2]+')" title="Open Day '+dm[1]+'.'+dm[2]+'">'+inline(c)+'</span>';
        return '<span class="rchip plain">'+inline(c)+'</span>';
      }).join('');
      h+='<div class="review-strip"><span class="rlab">🔁 Review first · 10 min</span>'+chips+'</div>';
      return;
    }
    const inner = mdToHtml(trimLines(b.lines).join('\n')).html;
    if (b.type==='misc'){ h+='<div class="miscblk">'+inner+'</div>'; return; }
    const meta = BLK_META[b.type];
    h+='<div class="blk" style="--bc:'+meta[1]+'"><div class="blab">'+meta[0]+' '+esc(b.label)+'</div>'+inner+'</div>';
  });
  h+='</section>';
  return h;
}
function detailedStageHTML(file, crumb, title){
  const md = FILES[file]||'';
  const top = splitTop(md);
  const tr = getTracker();
  const nu = nextUp(tr);
  const sessions = realLogRows(tr).length;
  const openSet = {};
  if (nu.page===FILE2PAGE[file] && typeof nu.w==='number') openSet[nu.w]=true;
  if (sessions===0) openSet[0]=true;

  let colorIdx=-1, pc='#64748b', pc2='#94a3b8';
  let body='', chips='';
  // preamble: drop the top-level "# ..." title line, render the rest
  const preLines = top.pre.filter(function(l){return !/^# /.test(l);});
  body += '<div class="miscblk">'+mdToHtml(trimLines(preLines).join('\n')).html+'</div>';
  top.secs.forEach(function(sec){
    if (sec.kind==='part'){
      colorIdx=(colorIdx+1)%PART_COLORS.length;
      pc=PART_COLORS[colorIdx][0]; pc2=PART_COLORS[colorIdx][1];
      const desc = trimLines(sec.lines).map(function(l){return inline(l);}).join(' ');
      body += '<div class="partbar" style="--pc:'+pc+';--pc2:'+pc2+'"><div class="pttl">PART '+esc(sec.roman)+' · '+inline(sec.title)+'</div>'
        +(desc?'<div class="pdesc">'+desc+'</div>':'')+'</div>';
      return;
    }
    // week
    const sd = splitDays(sec.lines);
    let milestone=''; const preRest=[];
    sd.pre.forEach(function(l){
      const m=l.match(/^\*\*Milestone:\*\*\s*(.*)$/);
      if (m) milestone=m[1]; else preRest.push(l);
    });
    let wb = '';
    const preHtml = mdToHtml(trimLines(preRest).join('\n')).html;
    if (preHtml.trim()) wb += '<div class="miscblk md">'+preHtml+'</div>';
    wb += sd.days.map(function(d){return renderDay(d, pc);}).join('');
    const open = openSet[sec.num] ? ' open' : '';
    body += '<details class="wk" id="week-'+sec.num+'" style="--pc:'+pc+'"'+open+'>'
      +'<summary><span class="wkno">W'+sec.num+'</span><div class="wkhead"><div class="wkt">'+inline(sec.title)+'</div>'
      +(milestone?'<div class="wkm">🎯 '+inline(milestone)+'</div>':'')
      +'</div><span class="chev">▼</span></summary><div class="wkbody md">'+wb+'</div></details>';
    chips += '<a class="wkchip" style="--pc:'+pc+'" onclick="openWeek(\'week-'+sec.num+'\')">W'+sec.num+'</a>';
  });
  let h='<div class="crumb">'+esc(crumb)+'</div><h1 class="pgtitle">'+esc(title)+'</h1>';
  h+='<div class="toc">'+chips+'</div>';
  h+='<div class="ctrlrow"><button onclick="setWeeks(true)">Expand all weeks</button><button onclick="setWeeks(false)">Collapse all</button></div>';
  h+='<div class="md">'+body+'</div>';
  return h;
}

/* ---------------- stage page: outline (weekly) ---------------- */
function outlineStageHTML(file, crumb, title, color){
  const md = FILES[file]||'';
  const lines = md.split('\n');
  const pre=[]; const weeks=[]; let gate=null; let cur=null;
  for (let k=0;k<lines.length;k++){
    const ln=lines[k];
    let m = ln.match(/^### (W[\d–-]+) — (.+)$/);
    if (m){ cur={num:m[1], title:m[2], lines:[]}; weeks.push(cur); continue; }
    m = ln.match(/^## 🚪 (.+)$/);
    if (m){ cur=gate={title:m[1], lines:[]}; continue; }
    if (/^## Weekly milestones/.test(ln)){ cur=null; continue; }
    if (cur) cur.lines.push(ln); else pre.push(ln);
  }
  function enhance(html){
    return html
      .replace(/<strong>(Deliverable|Build):<\/strong>/g,'<strong class="dlab">🛠 $1:</strong>')
      .replace(/<strong>(Checkpoint themes|Reproduce):<\/strong>/g,'<strong class="clab">🏁 $1:</strong>');
  }
  const preLines = pre.filter(function(l){return !/^# /.test(l);});
  let h='<div class="crumb">'+esc(crumb)+'</div><h1 class="pgtitle">'+esc(title)+'</h1>';
  h+='<div class="md">';
  h+='<div class="miscblk">'+mdToHtml(trimLines(preLines).join('\n')).html+'</div>';
  h+='<h2 id="weekly-milestones">Weekly milestones</h2>';
  weeks.forEach(function(w){
    h+='<section class="owk"><header><span class="daynum" style="--pc:'+color+'">'+esc(w.num)+'</span><h3>'+inline(w.title)+'</h3></header>'
      +enhance(mdToHtml(trimLines(w.lines).join('\n')).html)+'</section>';
  });
  if (gate){
    h+='<section class="gatecard"><header><h3>🚪 '+inline(gate.title)+'</h3></header>'
      +mdToHtml(trimLines(gate.lines).join('\n')).html+'</section>';
  }
  h+='</div>';
  return h;
}

/* ---------------- generic md page ---------------- */
function mdPageHTML(file, crumb, title){
  const res = mdToHtml(FILES[file]||'*file missing*');
  let h='<div class="crumb">'+esc(crumb)+'</div><h1 class="pgtitle">'+esc(title)+'</h1>';
  if (res.toc.length>2){
    h+='<div class="toc">'+res.toc.map(function(t){
      return '<a onclick="scrollToId(\''+t.id+'\')">'+esc(t.txt.replace(/[#*`]/g,'').slice(0,38))+'</a>';
    }).join('')+'</div>';
  }
  h+='<div class="md">'+res.html+'</div>';
  return h;
}

/* ---------------- overview ---------------- */
function ringSVG(pct,color){
  const r=26, c=2*Math.PI*r, off=c*(1-pct/100);
  return '<svg width="68" height="68" viewBox="0 0 68 68">'
    +'<circle cx="34" cy="34" r="'+r+'" fill="none" stroke="var(--line)" stroke-width="7"/>'
    +'<circle cx="34" cy="34" r="'+r+'" fill="none" stroke="'+color+'" stroke-width="7" stroke-linecap="round" '
    +'stroke-dasharray="'+c+'" stroke-dashoffset="'+off+'" transform="rotate(-90 34 34)"/>'
    +'<text x="34" y="39" text-anchor="middle" font-size="15" font-weight="700" fill="var(--ink)">'+pct+'%</text></svg>';
}
function cpChart(tr){
  const scored = tr.cps.filter(function(r){return r[2] && /\d/.test(r[2]);});
  if (!scored.length) return '<div class="empty">No checkpoint scores logged yet — they appear here after each Day 5.</div>';
  const W=Math.max(320, scored.length*54), H=150, max=10;
  let bars='';
  scored.forEach(function(r,idx){
    const v = parseFloat(r[2]); const h = Math.max(3,(v/max)*100);
    const x = 20+idx*52; const pass = v>=7;
    bars += '<rect x="'+x+'" y="'+(120-h)+'" width="32" height="'+h+'" rx="5" fill="'+(pass?'var(--ok)':'#ef4444')+'"/>'
      +'<text x="'+(x+16)+'" y="'+(112-h)+'" text-anchor="middle" font-size="11" fill="var(--ink)" font-weight="700">'+r[2]+'</text>'
      +'<text x="'+(x+16)+'" y="138" text-anchor="middle" font-size="9.5" fill="var(--muted)">'+esc(r[0])+'</text>';
  });
  return '<svg width="100%" viewBox="0 0 '+W+' '+H+'" preserveAspectRatio="xMinYMid meet">'
    +'<line x1="14" y1="120" x2="'+(W-10)+'" y2="120" stroke="var(--line)"/>'
    +'<line x1="14" y1="36" x2="'+(W-10)+'" y2="36" stroke="var(--line)" stroke-dasharray="4 4"/>'
    +'<text x="'+(W-12)+'" y="32" text-anchor="end" font-size="9.5" fill="var(--muted)">pass ≥ 7/10</text>'
    +bars+'</svg>';
}
function localFormDefaults(nu){
  const day = normalizeDay(LOCAL.draftDay || (nu && nu.w ? nu.w+'.'+nu.d : ''));
  const saved = day ? localSessionFor(day) : null;
  return saved || {date:todayISO(), day:day, review:'', daily:'', checkpoint:'', notes:''};
}
function renderLocalProgressCard(tr, nu){
  const d = localFormDefaults(nu);
  return '<div class="card localcard"><header><div><div class="sub">Android standalone</div><h3>Log progress on this device</h3></div>'
    +'<span class="badge now">browser-local</span></header>'
    +'<div class="localgrid">'
    +'<label class="localfield">Date<input id="lp-date" type="date" value="'+attr(d.date||todayISO())+'"></label>'
    +'<label class="localfield">Day<input id="lp-day" inputmode="decimal" placeholder="1.1" value="'+attr(d.day||'')+'"></label>'
    +'<label class="localfield">Review score<input id="lp-review" placeholder="3/4" value="'+attr(d.review||'')+'"></label>'
    +'<label class="localfield">Daily quiz<input id="lp-daily" placeholder="4/5" value="'+attr(d.daily||'')+'"></label>'
    +'<label class="localfield">Checkpoint<input id="lp-checkpoint" placeholder="7/10" value="'+attr(d.checkpoint||'')+'"></label>'
    +'</div>'
    +'<label class="localfield">Notes<textarea id="lp-notes" placeholder="What to remember next time">'+esc(d.notes||'')+'</textarea></label>'
    +'<div class="localactions"><button class="primary" type="button" onclick="saveSessionProgress()">Save / update</button>'
    +'<button type="button" onclick="prefillSessionDay()">Use next up</button>'
    +'<button type="button" onclick="exportLocalProgress()">Export backup</button>'
    +(LOCAL.sessions.length||Object.keys(LOCAL.tasks).length?'<button class="danger" type="button" onclick="clearLocalProgress()">Clear local</button>':'')
    +'</div><div class="localhint"><b>'+LOCAL.sessions.length+'</b> local session'+(LOCAL.sessions.length===1?'':'s')
    +' and <b>'+Object.keys(LOCAL.tasks).length+'</b> local checkbox change'+(Object.keys(LOCAL.tasks).length===1?'':'s')
    +' saved in this browser. It persists on Android Chrome unless this file/site data is cleared.</div></div>';
}
function readLocalForm(){
  const val = function(id){ const el=document.getElementById(id); return el ? el.value.trim() : ''; };
  return {
    date: val('lp-date') || todayISO(),
    day: normalizeDay(val('lp-day')),
    review: val('lp-review'),
    daily: val('lp-daily'),
    checkpoint: val('lp-checkpoint'),
    notes: val('lp-notes'),
    updatedAt: new Date().toISOString()
  };
}
function saveSessionProgress(){
  const rec = readLocalForm();
  if (!rec.day){ alert('Enter a day like 1.1.'); return; }
  const idx = LOCAL.sessions.findIndex(function(s){ return normalizeDay(s.day)===rec.day; });
  if (idx>=0) LOCAL.sessions[idx] = rec; else LOCAL.sessions.push(rec);
  LOCAL.draftDay = '';
  if (saveLocalProgress()) render();
}
function quickCompleteDay(day){
  const norm = normalizeDay(day);
  const existing = localSessionFor(norm);
  if (existing){ LOCAL.draftDay = norm; saveLocalProgress(); go('overview'); return; }
  LOCAL.sessions.push({date:todayISO(), day:norm, review:'', daily:'', checkpoint:'', notes:'', updatedAt:new Date().toISOString()});
  LOCAL.draftDay = norm;
  if (saveLocalProgress()) render();
}
function prefillSessionDay(){
  const tr = getTracker();
  const nu = nextUp(tr);
  const day = nu && nu.w ? nu.w+'.'+nu.d : '';
  const el = document.getElementById('lp-day');
  if (el && day) el.value = day;
}
function exportLocalProgress(){
  const data = JSON.stringify(LOCAL, null, 2);
  if (navigator.clipboard && navigator.clipboard.writeText){
    navigator.clipboard.writeText(data).then(function(){ alert('Local progress backup copied to clipboard.'); })
      .catch(function(){ alert(data); });
  } else alert(data);
}
function clearLocalProgress(){
  if (!confirm('Clear progress saved only in this browser? Markdown files are not changed.')) return;
  LOCAL = blankLocalProgress();
  saveLocalProgress();
  render();
}
function overviewHTML(){
  const tr = getTracker();
  let allDone=0, allTotal=0;
  for (let n=1;n<=5;n++){ const s=stageStats(tr,n); allDone+=s.done; allTotal+=s.total; }
  const pct = allTotal? Math.round(100*allDone/allTotal):0;
  const rows = realLogRows(tr);
  const nu = nextUp(tr);
  let h = '<div class="crumb">Dashboard</div><h1 class="pgtitle">Mathematics for AI</h1>';
  h += '<div class="hero"><h2>Read the papers. Derive the math.</h2>'
    +'<div class="sub">5 stages · 56 weeks · 5 × 90-minute sessions per week</div>'
    +'<div class="bigbar"><div style="width:'+Math.max(pct,1)+'%"></div></div>'
    +'<div class="stats"><span><b>'+pct+'%</b>program</span><span><b>'+allDone+' / '+allTotal+'</b>milestones</span>'
    +'<span><b>'+rows.length+'</b>sessions logged</span></div></div>';
  h += '<div class="card nextcard"><div><div class="sub">Next up</div><h3>'
    +esc(nu.label)+(nu.title? ' — '+esc(nu.title):'')+'</h3>'
    +'<div class="sub">'+(rows.length===0?'New? Open Stage 1 and do “Week 0 — Start Here” first (45 min, once). Then say':'Say')+' this day number to Claude to start the session.</div></div>'
    +(nu.id? '<button class="go" onclick="go(\''+nu.page+'\',\''+nu.id+'\')">Open session →</button>'
           : '<button class="go" onclick="go(\'stage-2\')">Stage 2 →</button>')
    +'</div>';
  h += renderLocalProgressCard(tr, nu);
  h += '<div class="section-h">Stages</div><div class="grid">';
  for (let n=1;n<=5;n++){
    const meta=STAGE_META[n], s=stageStats(tr,n);
    const active = s.pct>0 && s.pct<100;
    h += '<div class="card stagecard" onclick="go(\''+meta.id+'\')">'+ringSVG(s.pct,meta.color)
      +'<div><h3>Stage '+n+' · '+meta.name+'</h3>'
      +'<div class="sub">'+s.weeksDone+' / '+s.weeksTotal+' weeks</div>'
      +'<div style="margin-top:6px">'
      +(s.gateDone?'<span class="badge gate-done">🚪 gate passed</span>':'<span class="badge gate-open">🚪 gate ahead</span>')
      +(active?' <span class="badge now">in progress</span>':'')
      +'</div></div></div>';
  }
  h += '</div>';
  h += '<div class="section-h">Checkpoint scores</div><div class="chartwrap">'+cpChart(tr)+'</div>';
  h += '<div class="section-h">Recent sessions</div><div class="chartwrap">';
  if (rows.length){
    const recent = rows.slice(-8).reverse();
    h += '<table class="logtable"><tr><th>Date</th><th>Day</th><th>Review</th><th>Daily quiz</th><th>Checkpoint</th><th>Notes</th></tr>';
    recent.forEach(function(r){ h+='<tr>'+r.slice(0,6).map(function(c){return '<td>'+inline(c||'—')+'</td>';}).join('')+'</tr>'; });
    h += '</table>';
  } else h += '<div class="empty">No sessions logged yet. Tell Claude “Day 1.1” to begin — each session appends a row to MASTER-TRACKER.md.</div>';
  h += '</div>';
  return h;
}

/* ---------------- shell ---------------- */
const PAGES = {
  overview:{label:'Overview', render:overviewHTML},
  tracker:{label:'Master Tracker', render:function(){return mdPageHTML('MASTER-TRACKER.md','Tracking','Master Tracker');}},
  'stage-1':{label:'Stage 1 · Foundations', render:function(){return detailedStageHTML('stage-1-core-foundations.md','Stage 1 · full daily detail · 12 weeks + Week 0','Core Foundations');}},
  'stage-2':{label:'Stage 2 · ML Math', render:function(){return outlineStageHTML('stage-2-ml-math-layer.md','Stage 2 · outline · expands after the Stage 1 gate','ML Math Layer', STAGE_META[2].color);}},
  'stage-3':{label:'Stage 3 · Classical ML', render:function(){return outlineStageHTML('stage-3-classical-ml.md','Stage 3 · outline · expands after the Stage 2 gate','Classical ML with Rigor', STAGE_META[3].color);}},
  'stage-4':{label:'Stage 4 · Deep Learning', render:function(){return outlineStageHTML('stage-4-deep-learning.md','Stage 4 · outline · expands after the Stage 3 gate','Deep Learning', STAGE_META[4].color);}},
  'stage-5':{label:'Stage 5 · Research', render:function(){return outlineStageHTML('stage-5-research-fluency.md','Stage 5 · outline · expands after the Stage 4 gate','Research Fluency', STAGE_META[5].color);}},
  about:{label:'About & How-To', render:function(){return mdPageHTML('README.md','Guide','How this system works');}}
};
function currentPage(){
  const h = location.hash.replace(/^#/,'');
  const p = h.split('@')[0];
  return PAGES[p]? p : 'overview';
}
function currentAnchor(){
  const parts = location.hash.replace(/^#/,'').split('@');
  return parts[1]||null;
}
function renderNav(){
  const tr = getTracker();
  const cur = currentPage();
  let h='<a class="navbtn'+(cur==='overview'?' active':'')+'" href="#overview"><span>◉</span> Overview</a>';
  h+='<a class="navbtn'+(cur==='tracker'?' active':'')+'" href="#tracker"><span>📋</span> Master Tracker</a>';
  h+='<div class="nav-sec">Stages</div>';
  for (let n=1;n<=5;n++){
    const id=STAGE_META[n].id, s=stageStats(tr,n);
    h+='<a class="navbtn'+(cur===id?' active':'')+'" href="#'+id+'"><span>➀➁➂➃➄'.split('')[n-1]+'</span> '
      +STAGE_META[n].name+'<span class="mini">'+s.pct+'%</span></a>';
  }
  h+='<div class="nav-sec">Help</div>';
  h+='<a class="navbtn'+(cur==='about'?' active':'')+'" href="#about"><span>ℹ</span> About &amp; How-To</a>';
  document.getElementById('nav').innerHTML=h;
}
function render(){
  const p = currentPage();
  document.getElementById('page').innerHTML = PAGES[p].render();
  renderNav();
  const a = currentAnchor();
  if (a) setTimeout(function(){scrollToId(a);},60);
  else window.scrollTo(0,0);
  document.getElementById('foot').innerHTML =
    'Data: <span class="srcpill '+(LIVE?'live':'snap')+'">'+(LIVE?'LIVE':'SNAPSHOT')+'</span><br>'
    +(LIVE? 'reading .md files directly' : 'built '+esc(EMBED.builtAt)+'<br>re-run <b>build_dashboard.py</b> to refresh')
    +'<br>Local: '+LOCAL.sessions.length+' sessions, '+Object.keys(LOCAL.tasks).length+' checkboxes';
}
function scrollToId(id){
  const el = document.getElementById(id);
  if (!el) return;
  let p = el;
  while (p){ if (p.tagName==='DETAILS') p.open = true; p = p.parentElement; }
  el.scrollIntoView({behavior:'smooth',block:'start'});
  el.style.transition='none'; el.style.boxShadow='0 0 0 3px var(--flash)';
  setTimeout(function(){ el.style.transition='box-shadow 1.4s'; el.style.boxShadow=''; },800);
}
function openWeek(id){
  const el = document.getElementById(id);
  if (!el) return;
  el.open = true;
  el.scrollIntoView({behavior:'smooth',block:'start'});
}
function setWeeks(open){
  document.querySelectorAll('details.wk').forEach(function(d){ d.open = open; });
}
function go(page, anchor){
  const target = '#'+page+(anchor? '@'+anchor : '');
  if (location.hash === target) { const a=anchor; if(a) scrollToId(a); return; }
  location.hash = target;
}
function jumpDay(w,d){
  const id = 'day-'+w+'-'+d;
  let target=null;
  Object.keys(STAGE_META).forEach(function(n){
    const f = STAGE_META[n].file;
    const re = new RegExp('^### Day '+w+'\\.'+d+' ','m');
    if (!target && FILES[f] && re.test(FILES[f])) target = STAGE_META[n].id;
  });
  if (!target){ alert('Day '+w+'.'+d+' not found (only Stage 1 is expanded so far).'); return; }
  if (currentPage()===target){ scrollToId(id); } else go(target, id);
}
function jump(){
  const v = document.getElementById('jumpIn').value.trim();
  const m = v.match(/^(\d+)[.\s,-](\d+)$/);
  if (!m){ alert('Type a day like 3.2'); return; }
  jumpDay(+m[1], +m[2]);
}
/* theme */
function initTheme(){
  const saved = localStorage.getItem('mfa-theme');
  const dark = saved? saved==='dark' : window.matchMedia('(prefers-color-scheme: dark)').matches;
  document.documentElement.setAttribute('data-theme', dark?'dark':'light');
}
document.getElementById('themeBtn').addEventListener('click',function(){
  const cur = document.documentElement.getAttribute('data-theme');
  const nxt = cur==='dark'?'light':'dark';
  document.documentElement.setAttribute('data-theme',nxt);
  localStorage.setItem('mfa-theme',nxt);
});
document.getElementById('jumpBtn').addEventListener('click',jump);
document.getElementById('jumpIn').addEventListener('keydown',function(e){if(e.key==='Enter')jump();});
document.addEventListener('click',function(e){
  const btn = e.target.closest && e.target.closest('.taskcb');
  if (!btn) return;
  const key = btn.getAttribute('data-task-key');
  const fallback = btn.getAttribute('data-task-default')==='1';
  const cur = Object.prototype.hasOwnProperty.call(LOCAL.tasks,key) ? LOCAL.tasks[key] : fallback;
  LOCAL.tasks[key] = !cur;
  if (saveLocalProgress()) render();
});
window.addEventListener('hashchange',render);

async function boot(){
  initTheme();
  try{
    const names = Object.keys(EMBED.files);
    const fetched = {};
    await Promise.all(names.map(async function(n){
      const r = await fetch(n,{cache:'no-store'});
      if(!r.ok) throw new Error(n);
      fetched[n] = await r.text();
    }));
    FILES = fetched; LIVE = true;
  }catch(e){ /* file:// or offline → embedded snapshot */ }
  render();
}
boot();
</script>
</body>
</html>
"""

def main():
    files = {}
    for name in FILES:
        p = ROOT / name
        files[name] = p.read_text(encoding="utf-8") if p.exists() else f"*{name} not found*"
    data = {
        "builtAt": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "files": files,
    }
    # `</` could close the JSON script block early; escape it (legal JSON escape)
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = TEMPLATE.replace("__DATA_JSON__", payload)
    out = ROOT / "index.html"
    out.write_text(html, encoding="utf-8")
    print(f"wrote {out} ({out.stat().st_size//1024} KB)")

if __name__ == "__main__":
    main()
