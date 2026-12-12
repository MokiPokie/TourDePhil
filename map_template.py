import json

def build_elev_svg(prof):
  if len(prof) < 2:
    return "", "No data"
  W, H, pad = 246, 56, 4
  min_e, max_e = min(p["e"] for p in prof), max(p["e"] for p in prof)
  span_e, max_d = max(10.0, max_e - min_e), max(1.0, prof[-1]["d"])
  cols = {"bike": "#0284c7", "car": "#f97316", "train": "#ec4899", "boat": "#0d9488", "plane": "#8b5cf6"}
  fils = {"bike": "rgba(2,132,199,0.18)", "car": "rgba(249,115,22,0.22)", "train": "rgba(236,72,153,0.22)", "boat": "rgba(13,148,136,0.22)", "plane": "rgba(139,92,246,0.22)"}
  pts = [((p["d"] / max_d) * W, H - pad - ((p["e"] - min_e) / span_e) * (H - pad * 2), p["m"]) for p in prof]
  lt = chr(60)
  out = list()
  for i in range(1, len(pts)):
    x1, y1 = f"{pts[i-1][0]:.1f}", f"{pts[i-1][1]:.1f}"
    x2, y2, m = f"{pts[i][0]:.1f}", f"{pts[i][1]:.1f}", pts[i][2]
    out.append(f'{lt}path d="M {x1},{y1} L {x2},{y2} L {x2},{H} L {x1},{H} Z" fill="{fils.get(m, fils["bike"])}">{lt}/path>')
    out.append(f'{lt}line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{cols.get(m, cols["bike"])}" stroke-width="2.2" stroke-linecap="round">{lt}/line>')
  out.append(f'{lt}circle id="edot" r="3.5" fill="#ef4444" stroke="#fff" stroke-width="1.5" cx="{pts[-1][0]:.1f}" cy="{pts[-1][1]:.1f}">{lt}/circle>')
  return "".join(out), f"{round(min_e)}m – {round(max_e)}m"

def build_map_js(payload):
  js_lines = (
      "(function(){",
      "const dot=String.fromCharCode(46),data=__PAY__,gm='https://www'+dot+'google'+dot+'com/maps?q=';",
      "const lnk=(la,lo)=>'<'+'a href=\"'+gm+la+','+lo+'\" target=\"_blank\">Open in Google Maps ↗<'+'/a>';",
      "document.getElementById('gbtn').href=gm+data.latest.lat+','+data.latest.lon;",
      "const pf=data.elev_profile||list(),svg=document.getElementById('esvg'),edot=document.getElementById('edot'),me={bike:'🚴',car:'🚗',train:'🚆',boat:'⛴️',plane:'✈️'};",
      "if(pf.length>1&&edot){const W=246,H=56,pd=4,mn=Math.min(...pf.map(p=>p.e)),mx=Math.max(...pf.map(p=>p.e)),sp=Math.max(10,mx-mn),md=Math.max(1,pf[pf.length-1].d);const pts=pf.map(p=>[(p.d/md)*W,H-pd-((p.e-mn)/sp)*(H-pd*2),p]);svg.addEventListener('mousemove',e=>{const r=svg.getBoundingClientRect(),rx=((e.clientX-r.left)/r.width)*W;let cl=pts[0];for(const pt of pts)if(Math.abs(pt[0]-rx)<Math.abs(cl[0]-rx))cl=pt;edot.setAttribute('cx',cl[0].toFixed(1));edot.setAttribute('cy',cl[1].toFixed(1));const ago=Math.round(md-cl[2].d);document.getElementById('ehov').textContent=(me[cl[2].m]||'🚴')+' '+Math.round(cl[2].e)+'m ('+(ago===0?'now':'-'+ago+'km')+')';});}",
      "const css=document.createElement('link');css.rel='stylesheet';css.href='https://unpkg'+dot+'com/leaflet@1.9.4/dist/leaflet.css';document.head.appendChild(css);",
      "const js=document.createElement('script');js.src='https://unpkg'+dot+'com/leaflet@1.9.4/dist/leaflet.js';",
      "js.onload=function(){",
      "const ico=(em,sz,bg)=>L.divIcon({html:'<div style=\"font-size:'+sz+'px;line-height:1;background:'+bg+';border-radius:50%;width:'+(sz+10)+'px;height:'+(sz+10)+'px;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 6px rgba(0,0,0,0.35);border:2px solid #fff\">'+em+'</div>',className:'',iconSize:[sz+10,sz+10],iconAnchor:[(sz+10)/2,(sz+10)/2]});",
      "const ms={plane:{c:'#8b5cf6',b:'#ede9fe'},boat:{c:'#0d9488',b:'#ccfbf1'},train:{c:'#ec4899',b:'#fce7f3'},car:{c:'#f97316',b:'#ffedd5'}};",
      "const st=L.tileLayer('https://server'+dot+'arcgisonline'+dot+'com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}',{attribution:'Esri',maxZoom:19});",
      "const sat=L.tileLayer('https://server'+dot+'arcgisonline'+dot+'com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',{attribution:'Esri',maxZoom:19});",
      "const map=L.map('cmap',{center:[data.latest.lat,data.latest.lon],zoom:6,layers:[st]});",
      "const stopGrp=L.layerGroup().addTo(map),trnGrp=L.layerGroup().addTo(map);",
      "L.control.layers({'Street':st,'Satellite':sat},{'⛺ Rest Stops':stopGrp,'✈️⛴️🚆🚗 Transit Legs':trnGrp},{position:'topleft',collapsed:false}).addTo(map);",
      "const b=new Array();data.cycle_segments.forEach(s=>{if(s.length){L.polyline(s,{color:'#0284c7',weight:4}).addTo(map);s.forEach(p=>b.push(p));}});",
      "data.transits.forEach(t=>{const cf=ms[t.mode]||ms.plane;L.polyline(t.coords,{color:cf.c,weight:3.5,dashArray:'8,8',opacity:0.9}).addTo(trnGrp);L.marker(t.mid,{icon:ico(t.emoji,15,cf.b)}).addTo(trnGrp).bindPopup('<b>'+t.emoji+' '+t.label+'</b><br>'+t.km.toLocaleString()+' km ('+t.speed+' km/h)');});",
      "L.circleMarker([data.start.lat,data.start.lon],{radius:8,fillColor:'#16a34a',color:'#fff',weight:2.5,fillOpacity:1}).addTo(map).bindPopup('<b>🟢 Trip Start</b><br>'+new Date(data.start.time).toLocaleString()+'<br>'+lnk(data.start.lat,data.start.lon));",
      "data.stops.forEach(s=>L.marker([s.lat,s.lon],{icon:ico('⛺',15,'#f3e8ff')}).addTo(stopGrp).bindPopup('<b>⛺ Stop #'+s.num+' ('+s.hrs+'h)</b><br>Arr: '+new Date(s.arr).toLocaleString()+'<br>Dep: '+new Date(s.dep).toLocaleString()+'<br>'+lnk(s.lat,s.lon)));",
      "const liveRing=data.is_live?'border:2.5px solid #16a34a;animation:tdpRadar 1.8s infinite;':'border:2px solid #fff;';",
      "const latestIco=L.divIcon({html:'<div style=\"font-size:20px;line-height:1;background:'+(data.is_live?'#dcfce7':'#fee2e2')+';border-radius:50%;width:32px;height:32px;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 6px rgba(0,0,0,0.35);'+liveRing+'\">🚴</div>',className:'',iconSize:[32,32],iconAnchor:[16,16]});",
      "L.marker([data.latest.lat,data.latest.lon],{icon:latestIco,zIndexOffset:1000}).addTo(map).bindPopup('<b>🚴 Latest Position</b><br>'+new Date(data.latest.time).toLocaleString()+'<br>'+lnk(data.latest.lat,data.latest.lon));",
      "if(b.length)map.fitBounds(b,{padding:[35,35]});",
      "};document.head.appendChild(js);})();"
  )
  return "\n".join(js_lines).replace("__PAY__", payload).replace("list()", "[]")

def render_html(d):
  mk, w, lt = d["mode_km"], d.get("weather"), chr(60)
  svg_inner, elev_rng = build_elev_svg(d["elev_profile"])
  js_code = build_map_js(json.dumps(d))
  dot_s = "background:#16a34a;" if d["is_live"] else "background:#ef4444;"
  pill_s = "background:#f0fdf4;border:1px solid #bbf7d0;color:#14532d;" if d["is_live"] else "background:#fef2f2;border:1px solid #fecaca;color:#7f1d1d;"
  css_anim = "@keyframes tdpRadar{0%{box-shadow:0 0 0 0 rgba(22,163,74,0.75)}70%{box-shadow:0 0 0 14px rgba(22,163,74,0)}100%{box-shadow:0 0 0 0 rgba(22,163,74,0)}}"
  loc_top, weather_inner = "", ""
  if d["is_live"] and w:
    loc_label = w.get("loc") or f"{d['latest']['lat']:.2f}, {d['latest']['lon']:.2f}"
    loc_top = f'{lt}div style="display:flex;justify-content:space-between;align-items:center;font-size:10.5px;font-weight:700;color:#15803d;margin-top:14px">{lt}span>📍 {loc_label}{lt}/span>{lt}span style="font-size:8.5px;text-transform:uppercase;color:#16a34a;font-weight:700">Live Weather{lt}/span>{lt}/div>'
    fc_rows = "".join([f'{lt}div style="display:flex;justify-content:space-between;align-items:center;background:rgba(255,255,255,0.65);border-radius:6px;padding:3px 8px;font-size:10.5px;color:#14532d">{lt}span style="font-weight:700;width:38px">{f["day"]}{lt}/span>{lt}span style="font-size:13px;line-height:1">{f["icon"]}{lt}/span>{lt}span style="font-weight:800">{f["max"]}°{lt}span style="font-weight:500;color:#15803d">/{f["min"]}°{lt}/span>{lt}/span>{lt}span style="font-weight:700;color:#166534">💨 {f["wind"]} km/h{lt}/span>{lt}/div>' for f in w.get("forecast", list())])
    fc_wrap = f'{lt}div style="display:flex;flex-direction:column;gap:3px;border-top:1px dashed #bbf7d0;margin-top:6px;padding-top:6px">{fc_rows}{lt}/div>' if fc_rows else ""
    weather_inner = f'{lt}div style="border-top:1px solid #bbf7d0;margin-top:7px;padding-top:7px">{lt}div style="display:flex;justify-content:space-between;align-items:center;font-size:12px;color:#14532d">{lt}span style="display:flex;align-items:center;gap:5px">{lt}span style="font-size:15px;line-height:1">{w["icon"]}{lt}/span>{lt}b style="font-size:13px">{w["temp"]}°C{lt}/b> {lt}span style="font-size:11px;color:#166534">({w["desc"]}){lt}/span>{lt}/span>{lt}span style="font-weight:800;font-size:12px">💨 {w["wind"]} km/h {w["dir"]}{lt}/span>{lt}/div>{fc_wrap}{lt}/div>'
  elif not d["is_live"]:
    weather_inner = f'{lt}div style="border-top:1px solid #fecaca;margin-top:8px;padding-top:7px;display:flex;align-items:center;justify-content:center;gap:6px;font-size:12.5px;font-weight:700;color:#991b1b">{lt}span style="font-size:17px;line-height:1">🛌{lt}/span>{lt}span>Off ta bed{lt}/span>{lt}span style="font-size:15px;line-height:1">💤{lt}/span>{lt}/div>'
  parts = (
      f'{lt}!DOCTYPE html>{lt}html lang="en">{lt}head>{lt}meta charset="utf-8">{lt}meta name="viewport" content="width=device-width, initial-scale=1">{lt}meta http-equiv="refresh" content="900">{lt}title>Tour De Phil - Cycle Tracker{lt}/title>{lt}style>html,body{{margin:0;padding:0;width:100%;height:100%;overflow:hidden;font-family:sans-serif}}{css_anim}{lt}/style>{lt}/head>{lt}body>',
      f'{lt}div style="position:relative;width:100vw;height:100vh;overflow:hidden">{lt}div id="cmap" style="width:100%;height:100%;z-index:1">{lt}/div>',
      f'{lt}div style="position:absolute;top:14px;right:14px;z-index:1000;background:rgba(255,255,255,0.96);padding:14px;border-radius:12px;box-shadow:0 6px 20px rgba(0,0,0,0.15);width:285px;transform:scale(1.1);transform-origin:top right">',
      f'{lt}div title="Status: {d["last_event"]}" style="{pill_s}border-radius:14px;padding:10px 12px;margin-bottom:16px">{lt}div style="font-size:14px;font-weight:800;display:flex;align-items:center;gap:8px;letter-spacing:-0.01em">{lt}span style="height:10px;width:10px;border-radius:50%;display:inline-block;flex-shrink:0;{dot_s}">{lt}/span>{lt}span>Tour De Phil - Cycle Tracker{lt}/span>{lt}/div>{loc_top}{weather_inner}{lt}/div>',
