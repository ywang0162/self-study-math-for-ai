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
  --code-bg:#eef0f7; --flash:#fde68a;
}
[data-theme="dark"]{
  --bg:#0f1220; --panel:#181c2e; --ink:#e7eaf6; --muted:#9aa3c0; --line:#2a3050;
  --accent:#818cf8; --accent2:#a78bfa; --gold:#fbbf24; --gold-bg:#2a2410;
  --ok:#34d399; --shadow:0 1px 3px rgba(0,0,0,.4);
  --code-bg:#242a44; --flash:#574a12;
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
h1.pgtitle{margin:0 0 18px;font-size:28px;letter-spacing:-.3px}
/* markdown */
.md h1{font-size:24px;margin:38px 0 10px;padding-top:18px;border-top:2px solid var(--line);letter-spacing:-.3px}
.md h1:first-child{border-top:0;margin-top:4px;padding-top:0}
.md h2{font-size:20px;margin:30px 0 8px}
.md h3{font-size:17px;margin:26px 0 6px}
.md h3.day{background:var(--panel);border:1px solid var(--line);border-left:4px solid var(--accent);
  padding:10px 14px;border-radius:10px;box-shadow:var(--shadow)}
.md h4{font-size:15.5px;margin:20px 0 6px}
.md p{margin:8px 0}
.md ul,.md ol{margin:8px 0;padding-left:26px}
.md li{margin:3px 0}
.md blockquote{margin:12px 0;padding:10px 16px;border-left:4px solid var(--accent2);
  background:var(--panel);border-radius:0 10px 10px 0;color:var(--muted)}
.md blockquote p{margin:4px 0}
.md code{background:var(--code-bg);padding:1.5px 6px;border-radius:6px;font-size:.92em;
  font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
.md hr{border:0;border-top:1px solid var(--line);margin:26px 0}
.md table{border-collapse:collapse;width:100%;margin:12px 0;font-size:14px;background:var(--panel);
  border-radius:10px;overflow:hidden;box-shadow:var(--shadow)}
.md th{background:var(--code-bg);text-align:left;padding:8px 12px;font-size:12.5px;text-transform:uppercase;letter-spacing:.05em}
.md td{padding:8px 12px;border-top:1px solid var(--line);vertical-align:top}
.md a{color:var(--accent);text-decoration:none;border-bottom:1px dotted var(--accent)}
.md a:hover{border-bottom-style:solid}
.md details{margin:10px 0 16px;border:1px solid var(--line);border-left:4px solid var(--gold);
  border-radius:10px;background:var(--gold-bg);padding:0 14px}
.md details summary{cursor:pointer;padding:9px 0;font-weight:600;color:var(--gold);list-style:none;outline:none}
.md details summary::before{content:"🔑 ";font-size:.95em}
.md details summary::after{content:"  ▸ click to reveal";font-weight:400;font-size:12px;opacity:.7}
.md details[open] summary::after{content:"  ▾ shown"}
.md details>*:last-child{margin-bottom:12px}
.task{list-style:none;margin-left:-22px;display:flex;gap:9px;align-items:baseline}
.cb{display:inline-block;width:17px;height:17px;border-radius:5px;border:2px solid var(--muted);
  flex:0 0 17px;position:relative;top:3px}
.cb.done{background:var(--ok);border-color:var(--ok)}
.cb.done::after{content:"✓";color:#fff;font-size:12px;position:absolute;left:2.5px;top:-3px;font-weight:700}
.task.donetxt{color:var(--muted);text-decoration:line-through}
mark.flash{background:var(--flash);transition:background 1.5s}
/* toc */
.toc{position:sticky;top:0;background:var(--bg);padding:10px 0;z-index:5;display:flex;flex-wrap:nowrap;gap:6px;
  overflow-x:auto;scrollbar-width:thin;border-bottom:1px solid var(--line);margin-bottom:14px}
.toc a{font-size:12.5px;padding:5px 10px;border-radius:99px;background:var(--panel);border:1px solid var(--line);
  color:var(--muted);text-decoration:none;white-space:nowrap}
.toc a:hover{color:var(--accent);border-color:var(--accent)}
/* overview cards */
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
.badge{display:inline-block;font-size:11px;padding:2.5px 9px;border-radius:99px;font-weight:600}
.badge.gate-open{background:var(--code-bg);color:var(--muted)}
.badge.gate-done{background:var(--ok);color:#fff}
.badge.now{background:var(--accent);color:#fff}
.nextcard{display:flex;justify-content:space-between;align-items:center;gap:14px;flex-wrap:wrap;
  border-left:5px solid var(--accent)}
.nextcard .go{background:var(--accent);color:#fff;border:0;border-radius:10px;padding:10px 18px;
  font:inherit;font-weight:600;cursor:pointer}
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
  #main{padding:18px 14px 60px}
}
@media print{#side{display:none}#main{padding:0}}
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
  1:{id:'stage-1',file:'stage-1-core-foundations.md',name:'Core Foundations',color:'#6366f1',weeks:12},
  2:{id:'stage-2',file:'stage-2-ml-math-layer.md',name:'ML Math Layer',color:'#0ea5e9',weeks:10},
  3:{id:'stage-3',file:'stage-3-classical-ml.md',name:'Classical ML',color:'#10b981',weeks:10},
  4:{id:'stage-4',file:'stage-4-deep-learning.md',name:'Deep Learning',color:'#f59e0b',weeks:12},
  5:{id:'stage-5',file:'stage-5-research-fluency.md',name:'Research Fluency',color:'#ef4444',weeks:12}
};
const FILE2PAGE = {
  'MASTER-TRACKER.md':'tracker','README.md':'about',
  'stage-1-core-foundations.md':'stage-1','stage-2-ml-math-layer.md':'stage-2',
  'stage-3-classical-ml.md':'stage-3','stage-4-deep-learning.md':'stage-4',
  'stage-5-research-fluency.md':'stage-5'
};
let FILES = EMBED.files, LIVE = false;

/* ---------------- markdown ---------------- */
function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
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
    // raw html passthrough for details/summary
    if (/^<\/?(details|summary)/.test(t)){ close(); out.push(t); i++; continue; }
    // heading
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
      const cls = dm ? ' class="day"' : '';
      out.push('<h'+lvl+cls+' id="'+id+'">'+inline(txt)+'</h'+lvl+'>');
      const isW = /^W\d+\s/.test(txt);
      if (lvl<=2 || wm || isW || /Gate/i.test(txt)) toc.push({id:id, txt:txt, lvl:lvl});
      i++; continue;
    }
    // hr
    if (/^---+$/.test(t)){ close(); out.push('<hr>'); i++; continue; }
    // blockquote
    if (t.startsWith('>')){
      close(); const buf=[];
      while(i<lines.length && lines[i].trim().startsWith('>')){
        buf.push(lines[i].trim().replace(/^>\s?/,'')); i++;
      }
      out.push('<blockquote>'+buf.map(function(b){return b?('<p>'+inline(b)+'</p>'):'';}).join('')+'</blockquote>');
      continue;
    }
    // table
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
    // unordered list / tasks
    let m = line.match(/^\s*-\s+(.*)$/);
    if (m){
      if(ol){out.push('</ol>');ol=false;}
      if(!ul){out.push('<ul>');ul=true;}
      const task = m[1].match(/^\[( |x|X)\]\s+(.*)$/);
      if (task){
        const done = task[1] !== ' ';
        out.push('<li class="task'+(done?' donetxt':'')+'"><span class="cb'+(done?' done':'')+'"></span><span>'+inline(task[2])+'</span></li>');
      } else out.push('<li>'+inline(m[1])+'</li>');
      i++; continue;
    }
    // ordered list
    m = line.match(/^\s*(\d+)\.\s+(.*)$/);
    if (m){
      if(ul){out.push('</ul>');ul=false;}
      if(!ol){out.push('<ol>');ol=true;}
      out.push('<li value="'+m[1]+'">'+inline(m[2])+'</li>');
      i++; continue;
    }
    // blank
    if (t===''){ close(); i++; continue; }
    // paragraph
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
  return {label:'Day '+w+'.'+d, title: tm? tm[1] : '', id:'day-'+w+'-'+d, page:'stage-1'};
}

/* ---------------- pages ---------------- */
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
function overviewHTML(){
  const tr = parseTracker(FILES['MASTER-TRACKER.md']||'');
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
    +'<div class="sub">Say this day number to Claude to start the session.</div></div>'
    +(nu.id? '<button class="go" onclick="go(\''+nu.page+'\',\''+nu.id+'\')">Open session →</button>'
           : '<button class="go" onclick="go(\'stage-2\')">Stage 2 →</button>')
    +'</div>';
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
function mdPageHTML(file, crumb, title){
  const res = mdToHtml(FILES[file]||'*file missing*');
  let h='<div class="crumb">'+esc(crumb)+'</div><h1 class="pgtitle">'+esc(title)+'</h1>';
  if (res.toc.length>2){
    h+='<div class="toc">'+res.toc.map(function(t){
      return '<a href="javascript:void(0)" onclick="scrollToId(\''+t.id+'\')">'+esc(t.txt.replace(/[#*`]/g,'').slice(0,38))+'</a>';
    }).join('')+'</div>';
  }
  h+='<div class="md">'+res.html+'</div>';
  return h;
}

/* ---------------- shell ---------------- */
const PAGES = {
  overview:{label:'Overview', icon:'◉', render:overviewHTML},
  tracker:{label:'Master Tracker', icon:'📋', render:function(){return mdPageHTML('MASTER-TRACKER.md','Tracking','Master Tracker');}},
  'stage-1':{label:'Stage 1 · Foundations', icon:'➀', render:function(){return mdPageHTML('stage-1-core-foundations.md','Stage 1 — full daily detail','Core Foundations');}},
  'stage-2':{label:'Stage 2 · ML Math', icon:'➁', render:function(){return mdPageHTML('stage-2-ml-math-layer.md','Stage 2 — outline','ML Math Layer');}},
  'stage-3':{label:'Stage 3 · Classical ML', icon:'➂', render:function(){return mdPageHTML('stage-3-classical-ml.md','Stage 3 — outline','Classical ML with Rigor');}},
  'stage-4':{label:'Stage 4 · Deep Learning', icon:'➃', render:function(){return mdPageHTML('stage-4-deep-learning.md','Stage 4 — outline','Deep Learning');}},
  'stage-5':{label:'Stage 5 · Research', icon:'➄', render:function(){return mdPageHTML('stage-5-research-fluency.md','Stage 5 — outline','Research Fluency');}},
  about:{label:'About & How-To', icon:'ℹ', render:function(){return mdPageHTML('README.md','Guide','How this system works');}}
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
  const tr = parseTracker(FILES['MASTER-TRACKER.md']||'');
  const cur = currentPage();
  let h='<a class="navbtn'+(cur==='overview'?' active':'')+'" href="#overview"><span>◉</span> Overview</a>';
  h+='<a class="navbtn'+(cur==='tracker'?' active':'')+'" href="#tracker"><span>📋</span> Master Tracker</a>';
  h+='<div class="nav-sec">Stages</div>';
  for (let n=1;n<=5;n++){
    const id=STAGE_META[n].id, s=stageStats(tr,n);
    h+='<a class="navbtn'+(cur===id?' active':'')+'" href="#'+id+'"><span>'+PAGES[id].icon+'</span> '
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
    +(LIVE? 'reading .md files directly' : 'built '+esc(EMBED.builtAt)+'<br>re-run <b>build_dashboard.py</b> to refresh');
}
function scrollToId(id){
  const el = document.getElementById(id);
  if (!el) return;
  el.scrollIntoView({behavior:'smooth',block:'start'});
  el.classList.add('flash');
  el.style.transition='none'; el.style.background='var(--flash)';
  setTimeout(function(){ el.style.transition='background 1.6s'; el.style.background=''; },650);
}
function go(page, anchor){
  location.hash = '#'+page+(anchor? '@'+anchor : '');
}
function jump(){
  const v = document.getElementById('jumpIn').value.trim();
  const m = v.match(/^(\d+)[.\s,-](\d+)$/);
  if (!m){ alert('Type a day like 3.2'); return; }
  const id = 'day-'+m[1]+'-'+m[2];
  // find which stage file contains it
  let target=null;
  Object.keys(STAGE_META).forEach(function(n){
    const f = STAGE_META[n].file;
    const re = new RegExp('^### Day '+m[1]+'\\.'+m[2]+' ','m');
    if (!target && FILES[f] && re.test(FILES[f])) target = STAGE_META[n].id;
  });
  if (!target){ alert('Day '+m[1]+'.'+m[2]+' not found (only Stage 1 is expanded so far).'); return; }
  if (currentPage()===target){ scrollToId(id); } else go(target, id);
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
window.addEventListener('hashchange',render);

/* live-load attempt, then render */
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
