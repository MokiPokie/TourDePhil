from datetime import datetime, timezone
import json
import math
import xml.etree.ElementTree as ET
from global_land_mask import globe
import requests

# --- CONFIGURATION ---
MAPSHARE_ID = "REDACTED"
START_DATE = "2026-11-20T00:00z"
PASSWORD = ""
MIN_STOP_HOURS = 6.0
ACTIVE_TIMEOUT_MINS = 60
FORCE_LIVE_TEST = False  # Real live status detection

MANUAL_OVERRIDES = [
    {
        "p1": (-37.79, 144.95),
        "p2": (-38.14, 144.36),
        "mode": "train",
        "emoji": "🚆",
        "label": "Train",
    },
]

dot = chr(46)
hosts = [
    f"inreach{dot}garmin{dot}com",
    f"share{dot}garmin{dot}com",
    f"au-inreach{dot}garmin{dot}com",
]
URLS = [f"https://{h}/Feed/Share/{MAPSHARE_ID}?d1={START_DATE}" for h in hosts]


def haversine_km(lat1, lon1, lat2, lon2):
  R = 6371.0
  d_lat = math.radians(lat2 - lat1)
  d_lon = math.radians(lon2 - lon1)
  a = (
      math.sin(d_lat / 2) ** 2
      + math.cos(math.radians(lat1))
      * math.cos(math.radians(lat2))
      * math.sin(d_lon / 2) ** 2
  )
  return R * (2 * math.atan2(math.sqrt(a), math.sqrt(1 - a)))


def parse_iso(ts):
  return datetime.fromisoformat(ts.replace("Z", "+00:00"))


def check_override(lat1, lon1, lat2, lon2):
  for ov in MANUAL_OVERRIDES:
    if (
        haversine_km(lat1, lon1, ov["p1"][0], ov["p1"][1]) < 15.0
        and haversine_km(lat2, lon2, ov["p2"][0], ov["p2"][1]) < 15.0
    ):
      return ov["mode"], ov["emoji"], ov["label"]
  return None


def is_open_water_crossing(lat1, lon1, lat2, lon2, seg_km, speed_kmh):
  if seg_km < 15.0 or speed_kmh < 18.0:
    return False
  water_hits = 0
  for frac in (0.2, 0.35, 0.5, 0.65, 0.8):
    lat = lat1 + (lat2 - lat1) * frac
    lon = lon1 + (lon2 - lon1) * frac
    if not globe.is_land(lat, lon):
      water_hits += 1
  return water_hits >= 4


def classify_transit(km, speed_kmh, over_water, is_train_leg):
  if km > 300 or speed_kmh > 150:
    return "plane", "✈️", "Flight"
  elif over_water:
    return "boat", "⛴️", "Boat / Ferry"
  elif is_train_leg:
    return "train", "🚆", "Train"
  else:
    return "car", "🚗", "Car"


def fetch_live_weather(lat, lon):
  wmo_icons = {
      0: ("☀️", "Clear"),
      1: ("🌤️", "Mostly Clear"),
      2: ("⛅", "Partly Cloudy"),
      3: ("☁️", "Overcast"),
      45: ("🌫️", "Fog"),
      48: ("🌫️", "Rime Fog"),
      51: ("🌦️", "Light Drizzle"),
      53: ("🌦️", "Drizzle"),
      55: ("🌧️", "Heavy Drizzle"),
      61: ("🌧️", "Light Rain"),
      63: ("🌧️", "Rain"),
      65: ("🌧️", "Heavy Rain"),
      71: ("🌨️", "Light Snow"),
      73: ("🌨️", "Snow"),
      75: ("❄️", "Heavy Snow"),
      80: ("🌦️", "Showers"),
      81: ("🌧️", "Rain Showers"),
      82: ("⛈️", "Heavy Showers"),
      95: ("⛈️", "Thunderstorm"),
  }
  loc_name = ""
  headers = {"User-Agent": "TourDePhilCycleTracker/1.0"}
  try:
    n_url = f"https://nominatim{dot}openstreetmap{dot}org/reverse?format=jsonv2&lat={lat}&lon={lon}&zoom=10"
    nr = requests.get(n_url, headers=headers, timeout=6)
    if nr.status_code == 200:
      addr = nr.json().get("address", {})
      town = (
          addr.get("city")
          or addr.get("town")
          or addr.get("suburb")
          or addr.get("village")
          or addr.get("county")
          or ""
      )
      region = addr.get("state") or addr.get("country") or ""
      loc_name = (
          f"{town}, {region}" if (town and region) else (town or region)
      )
  except Exception:
    pass

  if not loc_name:
    try:
      g_url = f"https://api{dot}bigdatacloud{dot}net/data/reverse-geocode-client?latitude={lat}&longitude={lon}&localityLanguage=en"
      gr = requests.get(g_url, headers=headers, timeout=6)
      if gr.status_code == 200:
        gd = gr.json()
        town = gd.get("city") or gd.get("locality") or ""
        region = (
            gd.get("principalSubdivision") or gd.get("countryName") or ""
        )
        loc_name = (
            f"{town}, {region}" if (town and region) else (town or region)
        )
    except Exception:
      pass

  try:
    w_url = (
        f"https://api{dot}open-meteo{dot}com/v1/forecast?"
        f"latitude={lat}&longitude={lon}"
        "&current=temperature_2m,wind_speed_10m,wind_direction_10m,weather_code"
        "&daily=weather_code,temperature_2m_max,temperature_2m_min,wind_speed_10m_max"
        "&timezone=auto&forecast_days=3"
    )
    r = requests.get(w_url, timeout=8)
    if r.status_code == 200:
      data_w = r.json()
      cur = data_w.get("current", {})
      code = cur.get("weather_code", 0)
      icon, desc = wmo_icons.get(code, ("🌡️", "Weather"))
      dirs = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
      deg = cur.get("wind_direction_10m", 0)
      wdir = dirs[round(deg / 45) % 8]
      daily = data_w.get("daily", {})
      fc_list = []
      times = daily.get("time", [])
      for idx in range(min(3, len(times))):
        d_code = daily["weather_code"][idx]
        d_icon = wmo_icons.get(d_code, ("🌡️", ""))[0]
        day_lbl = (
            "Today"
            if idx == 0
            else datetime.fromisoformat(times[idx]).strftime("%a")
        )
        fc_list.append({
            "day": day_lbl,
            "icon": d_icon,
            "max": round(daily["temperature_2m_max"][idx]),
            "min": round(daily["temperature_2m_min"][idx]),
            "wind": round(daily["wind_speed_10m_max"][idx]),
        })
      return {
          "loc": loc_name,
          "temp": round(cur.get("temperature_2m", 0), 1),
          "wind": round(cur.get("wind_speed_10m", 0)),
          "dir": wdir,
          "icon": icon,
          "desc": desc,
          "forecast": fc_list,
      }
  except Exception:
    pass
  return None


def build_elev_svg(prof):
  if len(prof) < 2:
    return "", "No data"
  W, H, pad = 246, 56, 4
  min_e, max_e = min(p["e"] for p in prof), max(p["e"] for p in prof)
  span_e, max_d = max(10.0, max_e - min_e), max(1.0, prof[-1]["d"])
  cols = {
      "bike": "#0284c7",
      "car": "#f97316",
      "train": "#ec4899",
      "boat": "#0d9488",
      "plane": "#8b5cf6",
  }
  fils = {
      "bike": "rgba(2,132,199,0.18)",
      "car": "rgba(249,115,22,0.22)",
      "train": "rgba(236,72,153,0.22)",
      "boat": "rgba(13,148,136,0.22)",
      "plane": "rgba(139,92,246,0.22)",
  }
  pts = [
      (
          (p["d"] / max_d) * W,
          H - pad - ((p["e"] - min_e) / span_e) * (H - pad * 2),
          p["m"],
      )
      for p in prof
  ]
  lt = chr(60)
  out = []
  for i in range(1, len(pts)):
    x1, y1 = f"{pts[i-1][0]:.1f}", f"{pts[i-1][1]:.1f}"
    x2, y2, m = f"{pts[i][0]:.1f}", f"{pts[i][1]:.1f}", pts[i][2]
    out.append(
        f'{lt}path d="M {x1},{y1} L {x2},{y2} L {x2},{H} L {x1},{H} Z"'
        f' fill="{fils.get(m, fils["bike"])}">{lt}/path>'
    )
    out.append(
        f'{lt}line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"'
        f' stroke="{cols.get(m, cols["bike"])}" stroke-width="2.2"'
        f' stroke-linecap="round">{lt}/line>'
    )
  out.append(
      f'{lt}circle id="edot" r="3.5" fill="#ef4444" stroke="#fff"'
      f' stroke-width="1.5" cx="{pts[-1][0]:.1f}"'
      f' cy="{pts[-1][1]:.1f}">{lt}/circle>'
  )
  return "".join(out), f"{round(min_e)}m – {round(max_e)}m"


def build_map_js(payload):
  return """(function(){
  const dot=String.fromCharCode(46),data=__PAY__,gm='https://www'+dot+'google'+dot+'com/maps?q=';
  const lnk=(la,lo)=>'<'+'a href="'+gm+la+','+lo+'" target="_blank">Open in Google Maps ↗<'+'/a>';
  document.getElementById('gbtn').href=gm+data.latest.lat+','+data.latest.lon;
  const pf=data.elev_profile||[],svg=document.getElementById('esvg'),edot=document.getElementById('edot'),me={bike:'🚴',car:'🚗',train:'🚆',boat:'⛴️',plane:'✈️'};
  if(pf.length>1&&edot){
    const W=246,H=56,pd=4,mn=Math.min(...pf.map(p=>p.e)),mx=Math.max(...pf.map(p=>p.e)),sp=Math.max(10,mx-mn),md=Math.max(1,pf[pf.length-1].d);
    const pts=pf.map(p=>[(p.d/md)*W,H-pd-((p.e-mn)/sp)*(H-pd*2),p]);
    svg.addEventListener('mousemove',e=>{
      const r=svg.getBoundingClientRect(),rx=((e.clientX-r.left)/r.width)*W;
      let cl=pts[0];for(const pt of pts)if(Math.abs(pt[0]-rx)<Math.abs(cl[0]-rx))cl=pt;
      edot.setAttribute('cx',cl[0].toFixed(1));edot.setAttribute('cy',cl[1].toFixed(1));
      const ago=Math.round(md-cl[2].d);document.getElementById('ehov').textContent=(me[cl[2].m]||'🚴')+' '+Math.round(cl[2].e)+'m ('+(ago===0?'now':'-'+ago+'km')+')';
    });
  }
  const css=document.createElement('link');css.rel='stylesheet';css.href='https://unpkg'+dot+'com/leaflet@1.9.4/dist/leaflet.css';document.head.appendChild(css);
  const js=document.createElement('script');js.src='https://unpkg'+dot+'com/leaflet@1.9.4/dist/leaflet.js';
  js.onload=function(){
    const ico=(em,sz,bg)=>L.divIcon({html:'<div style="font-size:'+sz+'px;line-height:1;background:'+bg+';border-radius:50%;width:'+(sz+10)+'px;height:'+(sz+10)+'px;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 6px rgba(0,0,0,0.35);border:2px solid #fff">'+em+'</div>',className:'',iconSize:[sz+10,sz+10],iconAnchor:[(sz+10)/2,(sz+10)/2]});
    const ms={plane:{c:'#8b5cf6',b:'#ede9fe'},boat:{c:'#0d9488',b:'#ccfbf1'},train:{c:'#ec4899',b:'#fce7f3'},car:{c:'#f97316',b:'#ffedd5'}};
    const st=L.tileLayer('https://server'+dot+'arcgisonline'+dot+'com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}',{attribution:'Esri',maxZoom:19});
    const sat=L.tileLayer('https://server'+dot+'arcgisonline'+dot+'com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',{attribution:'Esri',maxZoom:19});
    const map=L.map('cmap',{center:[data.latest.lat,data.latest.lon],zoom:6,layers:[st]});
    const stopGrp=L.layerGroup().addTo(map),trnGrp=L.layerGroup().addTo(map);
    L.control.layers({'Street':st,'Satellite':sat},{'⛺ Rest Stops':stopGrp,'✈️⛴️🚆🚗 Transit Legs':trnGrp},{position:'topleft',collapsed:false}).addTo(map);
    const b=[];
