from datetime import datetime, timezone
from zoneinfo import ZoneInfo
import math
import os
import xml.etree.ElementTree as ET
from global_land_mask import globe
import requests
from manual_data import (
    MANUAL_OVERRIDES,
    MANUAL_POINTS,
    MEL_GEELONG_VIA,
    NAMPHE_VIENGPHOUKHA_VIA,
    WARRNAMBOOL_PF_VIA,
)

# --- CONFIGURATION ---
MAPSHARE_ID = os.environ.get("MAPSHARE_ID", "").strip()

START_DATE = "2026-11-20T00:00z"
PASSWORD = ""
MIN_STOP_HOURS = 6.0
ACTIVE_TIMEOUT_MINS = 60
WORKER_URL = "https://tourdephil-garmin-proxy.mokipokie.workers.dev"
FORCE_LIVE_TEST = False  # Set to True to preview live weather & pulsing dot; set to False for real live behavior

dot = chr(46)
hosts = [
    f"inreach{dot}garmin{dot}com",
    f"share{dot}garmin{dot}com",
    f"au-inreach{dot}garmin{dot}com",
]
URLS = (
    [f"https://{h}/Feed/Share/{MAPSHARE_ID}?d1={START_DATE}" for h in hosts]
    if MAPSHARE_ID
    else []
)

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

def check_override(lat1, lon1, lat2, lon2, hrs=0.0, t1="", t2=""):
  # Match any daytime river segment from Tha Ton pier (lon >= 99.36287) to Chiang Rai pier (lon <= 99.60720)
  if (
      hrs < MIN_STOP_HOURS
      and 19.98 <= lat1 <= 20.065
      and 19.98 <= lat2 <= 20.065
      and 99.36287 <= lon1 <= 99.60720
      and 99.36287 <= lon2 <= 99.60720
  ):
    return "boat", "⛴️", "Boat"

  for ov in MANUAL_OVERRIDES:
    if "t1" in ov and "t2" in ov:
      if t1 and t2 and ov["t1"] <= t1 and t2 <= ov["t2"]:
        return ov["mode"], ov["emoji"], ov["label"]
      continue
    rad = ov.get("rad", 15.0)
    if (
        haversine_km(lat1, lon1, ov["p1"][0], ov["p1"][1]) < rad
        and haversine_km(lat2, lon2, ov["p2"][0], ov["p2"][1]) < rad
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
    return "boat", "⛴️", "Boat"
  elif is_train_leg:
    return "train", "🚆", "Train"
  else:
    return "car", "🚗", "Car"

def fetch_live_weather(lat, lon):
  """Fetches free current weather, 3-day forecast, and town/city name."""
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

  # 1. Reverse-geocode exact GPS pin to town/city name (Nominatim + BigDataCloud backup)
  loc_name = ""
  headers = {"User-Agent": "TourDePhilCycleTracker/1.0", "Accept-Language": "en"}
  try:
    n_url = f"https://nominatim{dot}openstreetmap{dot}org/reverse?format=jsonv2&lat={lat}&lon={lon}&zoom=10&accept-language=en"
    nr = requests.get(n_url, headers=headers, timeout=5)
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
      gr = requests.get(g_url, headers=headers, timeout=5)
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

  # 2. Fetch current weather + 3-day local forecast from Open-Meteo
  try:
    w_url = (
        f"https://api{dot}open-meteo{dot}com/v1/forecast?"
        f"latitude={lat}&longitude={lon}"
        "&current=temperature_2m,wind_speed_10m,wind_direction_10m,weather_code"
        "&daily=weather_code,temperature_2m_max,temperature_2m_min,wind_speed_10m_max"
        "&timezone=auto&forecast_days=3"
    )
    r = requests.get(w_url, timeout=6)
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
          "tz": data_w.get("timezone", ""),
          "tz_abbr": data_w.get("timezone_abbreviation", ""),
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

BACKUP_KML = "garmin_backup.kml"
auth = ("", PASSWORD) if PASSWORD else None
xml_data = None
for u in URLS:
  try:
    r = requests.get(u, auth=auth, timeout=30)
    if r.status_code == 200 and "<kml" in r.text.lower():
      xml_data = r.text
      with open(BACKUP_KML, "w", encoding="utf-8") as bf:
        bf.write(xml_data)
      print(f"💾 Updated {BACKUP_KML}")
      break
  except Exception as e:
    print(f"Skipping {u}: {e}")

if not xml_data and os.path.exists(BACKUP_KML):
  print(f"⚠️ Garmin feed unreachable; building from offline {BACKUP_KML}.")
  with open(BACKUP_KML, "r", encoding="utf-8") as bf:
    xml_data = bf.read()

if not xml_data:
  print("⚠️ Garmin feed unreachable and no local backup found; keeping existing index.html.")
  raise SystemExit(0)

root = ET.fromstring(xml_data)
raw_points = []
for elem in root.iter():
  if elem.tag.endswith("Placemark"):
    ts = coords = txt = evt = ""
    for child in elem.iter():
      if child.tag.endswith("when") and child.text:
        ts = child.text.strip()
      elif child.tag.endswith("Point"):
        for p in child:
          if p.tag.endswith("coordinates") and p.text:
            coords = p.text.strip()
      elif child.tag.endswith("Data"):
        d_name = child.attrib.get("name", "")
        for v in child:
          if v.tag.endswith("value") and v.text:
            if d_name == "Text":
              txt = v.text.strip()
            elif d_name == "Event":
              evt = v.text.strip()
    if coords:
      parts = coords.split(",")
      if len(parts) >= 2:
        raw_points.append({
            "time": ts,
            "lat": float(parts[1]),
            "lon": float(parts[0]),
            "ele": float(parts[2]) if len(parts) > 2 else 0.0,
            "text": txt,
            "event": evt,
        })

START_UTC = "2026-11-21T15:00:00Z"  # 04:00 AM NZDT on 22 Nov 2026
raw_points.extend(MANUAL_POINTS)
raw_points = [p for p in raw_points if p["time"] >= START_UTC]
raw_points.sort(key=lambda p: p["time"])
clean_points, seen = [], set()
for p in raw_points:
  if p["time"] in seen:
    if clean_points:
      if p["text"]:
        clean_points[-1]["text"] = p["text"]
      if "turned off" in p["event"].lower():
        clean_points[-1]["event"] = p["event"]
    continue
  if p["time"]:
    seen.add(p["time"])
    p["dt"] = parse_iso(p["time"])
  else:
    p["dt"] = None
  clean_points.append(p)

cycle_segments = [[]]
transits = []
stops = []
waypoints = []
cycle_km = 0.0
session_cycle_km = 0.0
session_travel_km = 0.0
session_hrs = 0.0
mode_km = {"plane": 0.0, "boat": 0.0, "train": 0.0, "car": 0.0}

in_car = False

elev_log = [{"km": 0.0, "ele": round(clean_points[0]["ele"], 1), "m": "bike"}]
cycle_segments[0].append([clean_points[0]["lat"], clean_points[0]["lon"]])

for i in range(1, len(clean_points)):
  prev, curr = clean_points[i - 1], clean_points[i]
  seg_km = haversine_km(prev["lat"], prev["lon"], curr["lat"], curr["lon"])
  hrs = 0.0
  if prev["dt"] and curr["dt"]:
    hrs = (curr["dt"] - prev["dt"]).total_seconds() / 3600.0
  speed = (seg_km / hrs) if hrs > 0 else 0.0

  override = check_override(prev["lat"], prev["lon"], curr["lat"], curr["lon"], hrs, prev["time"], curr["time"])
    
  over_water = is_open_water_crossing(prev["lat"], prev["lon"], curr["lat"], curr["lon"], seg_km, speed)

  is_train_leg = (not over_water) and (seg_km > 15.0 and speed > 115.0)
  is_car_leg = (not is_train_leg) and (
      (seg_km > 40.0) or (seg_km > 3.5 and speed > 36.0)
  )
  if (
      in_car
      and not is_train_leg
      and seg_km > 1.0
      and speed > 18.0
      and hrs <= 0.5
  ):
    is_car_leg = True

  is_transit = (
      bool(override)
      or (seg_km > 300.0)
      or (speed > 150.0)
      or over_water
      or is_train_leg
      or is_car_leg
  )

  if not is_transit:
    in_car = False
    cycle_km += seg_km
    session_cycle_km += seg_km
    session_travel_km += seg_km
    session_hrs += hrs
    cycle_segments[-1].append([curr["lat"], curr["lon"]])
    tot_so_far = cycle_km + sum(mode_km.values())
    elev_log.append(
        {"km": round(tot_so_far, 2), "ele": round(curr["ele"], 1), "m": "bike"}
    )

    if hrs >= MIN_STOP_HOURS and seg_km < 15.0:
      cycled_since = max(0.0, session_cycle_km - seg_km)
      traveled_since = max(0.0, session_travel_km - seg_km)
      hrs_since = max(0.0, session_hrs - hrs)
      if (
          stops
          and haversine_km(stops[-1]["lat"], stops[-1]["lon"], prev["lat"], prev["lon"]) < 1.0
          and traveled_since < 15.0
      ):
        stops[-1]["dep"] = curr["time"]
        stops[-1]["hrs"] = round(stops[-1]["hrs"] + hrs, 1)
        stops[-1]["session_km"] = round(stops[-1]["session_km"] + cycled_since, 1)
        stops[-1]["travel_km"] = round(stops[-1]["travel_km"] + traveled_since, 1)
        stops[-1]["travel_hrs"] = round(stops[-1]["travel_hrs"] + hrs_since, 1)
      else:
        stops.append({
            "num": len(stops) + 1,
            "lat": prev["lat"],
            "lon": prev["lon"],
            "arr": prev["time"],
            "dep": curr["time"],
            "hrs": round(hrs, 1),
            "session_km": round(cycled_since, 1),
            "travel_km": round(traveled_since, 1),
            "travel_hrs": round(hrs_since, 1),
        })
      session_cycle_km = seg_km
      session_travel_km = seg_km
      session_hrs = 0.0
  else:
    session_travel_km += seg_km
    session_hrs += hrs
    if override:
      mode, emoji, label = override
    else:
      mode, emoji, label = classify_transit(
          seg_km, speed, over_water, is_train_leg
      )

    in_car = mode == "car"
    mode_km[mode] += seg_km
    tot_so_far = cycle_km + sum(mode_km.values())
    elev_log.append(
        {"km": round(tot_so_far, 2), "ele": round(curr["ele"], 1), "m": mode}
    )

    can_merge = (
        transits
        and transits[-1]["mode"] == mode
        and transits[-1]["coords"][-1] == [prev["lat"], prev["lon"]]
    )
    if can_merge:
      transits[-1]["coords"].append([curr["lat"], curr["lon"]])
      transits[-1]["km"] = round(transits[-1]["km"] + seg_km, 1)
      transits[-1]["arr_time"] = curr["time"]
      mid_idx = len(transits[-1]["coords"]) // 2
      transits[-1]["mid"] = transits[-1]["coords"][mid_idx]
    else:
      transits.append({
          "mode": mode,
          "emoji": emoji,
          "label": label,
          "coords": [[prev["lat"], prev["lon"]], [curr["lat"], curr["lon"]]],
          "mid": [
              (prev["lat"] + curr["lat"]) / 2.0,
              (prev["lon"] + curr["lon"]) / 2.0,
          ],
          "km": round(seg_km, 1),
          "dep_time": prev["time"],
          "arr_time": curr["time"],
      })
    cycle_segments.append([[curr["lat"], curr["lon"]]])

  if curr["text"]:
    waypoints.append({
        "lat": curr["lat"],
        "lon": curr["lon"],
        "time": curr["time"],
        "text": curr["text"],
    })

for t in transits:
  if (
      t["mode"] == "train"
      and len(t["coords"]) == 2
      and haversine_km(t["coords"][0][0], t["coords"][0][1], -37.79, 144.95) < 15.0
      and haversine_km(t["coords"][-1][0], t["coords"][-1][1], -38.14, 144.36) < 15.0
  ):
    old_km = t["km"]
    shaped = [t["coords"][0]] + MEL_GEELONG_VIA + [t["coords"][-1]]
    new_km = sum(
        haversine_km(shaped[j][0], shaped[j][1], shaped[j + 1][0], shaped[j + 1][1])
        for j in range(len(shaped) - 1)
    )
    t["coords"] = shaped
    t["km"] = round(new_km, 1)
    t["mid"] = shaped[len(shaped) // 2]
    diff_km = new_km - old_km
    mode_km["train"] = round(mode_km["train"] + diff_km, 1)
    for s in stops:
      if s["arr"] >= t["arr_time"]:
        s["travel_km"] = round(s["travel_km"] + diff_km, 1)
        break
    else:
      session_travel_km += diff_km

for seg in cycle_segments:
  for idx in range(len(seg) - 1):
    p1, p2 = seg[idx], seg[idx + 1]
    if (
        haversine_km(p1[0], p1[1], p2[0], p2[1]) > 10.0
        and haversine_km(p1[0], p1[1], -38.38, 142.48) < 12.0
        and haversine_km(p2[0], p2[1], -38.38, 142.24) < 12.0
    ):
      old_km = haversine_km(p1[0], p1[1], p2[0], p2[1])
      shaped = [p1] + WARRNAMBOOL_PF_VIA + [p2]
      new_km = sum(
          haversine_km(shaped[j][0], shaped[j][1], shaped[j + 1][0], shaped[j + 1][1])
          for j in range(len(shaped) - 1)
      )
      seg[idx : idx + 2] = shaped
      diff_km = new_km - old_km
      cycle_km += diff_km
      for s in stops:
        if haversine_km(s["lat"], s["lon"], p2[0], p2[1]) < 15.0:
          s["session_km"] = round(s["session_km"] + diff_km, 1)
          s["travel_km"] = round(s["travel_km"] + diff_km, 1)
          break
      else:
        session_cycle_km += diff_km
        session_travel_km += diff_km
      break

for seg in cycle_segments:
  for idx in range(len(seg) - 1):
    p1, p2 = seg[idx], seg[idx + 1]
    if (
        haversine_km(p1[0], p1[1], p2[0], p2[1]) > 10.0
        and haversine_km(p1[0], p1[1], 20.543020, 100.975306) < 5.0
        and haversine_km(p2[0], p2[1], 20.672522, 101.064309) < 5.0
    ):
      old_km = haversine_km(p1[0], p1[1], p2[0], p2[1])
      shaped = [p1] + NAMPHE_VIENGPHOUKHA_VIA + [p2]
      new_km = sum(
          haversine_km(shaped[j][0], shaped[j][1], shaped[j + 1][0], shaped[j + 1][1])
          for j in range(len(shaped) - 1)
      )
      seg[idx : idx + 2] = shaped
      diff_km = new_km - old_km
      cycle_km += diff_km
      for s in stops:
        if haversine_km(s["lat"], s["lon"], p2[0], p2[1]) < 15.0:
          s["session_km"] = round(s["session_km"] + diff_km, 1)
          s["travel_km"] = round(s["travel_km"] + diff_km, 1)
          break
      else:
        session_cycle_km += diff_km
        session_travel_km += diff_km
      break

latest = clean_points[-1]
mins_since_ping = (
    datetime.now(timezone.utc) - (latest["dt"] or parse_iso(latest["time"]))
).total_seconds() / 60.0
turned_off = "turned off" in latest.get("event", "").lower()
is_live = FORCE_LIVE_TEST or (
    (not turned_off) and (mins_since_ping <= ACTIVE_TIMEOUT_MINS)
)

live_weather = fetch_live_weather(latest["lat"], latest["lon"])

transit_km = sum(mode_km.values())
world_total_km = cycle_km + transit_km


def smooth_elevation(log):
  if len(log) < 3:
    return log

  # Step 1: 5-point median filter (kills sudden GPS spikes & dropouts)
  med = []
  for i in range(len(log)):
    win = sorted(
        log[j]["ele"] for j in range(max(0, i - 2), min(len(log), i + 3))
    )
    med.append(win[len(win) // 2])

  # Step 2: 3-point weighted average [0.25, 0.5, 0.25] (smooths minor jitter)
  smoothed = []
  for i, pt in enumerate(log):
    if i == 0 or i == len(log) - 1:
      val = med[i]
    else:
      val = 0.25 * med[i - 1] + 0.50 * med[i] + 0.25 * med[i + 1]
    smoothed.append({**pt, "ele": round(val, 1)})
  return smoothed


elev_log = smooth_elevation(elev_log)

cutoff_km = max(0.0, world_total_km - 50.0)
start_idx = 0
for idx, pt in enumerate(elev_log):
  if pt["km"] >= cutoff_km:
    start_idx = max(0, idx - 1)
    break

elev_50 = [
    {
        "d": round(max(0.0, pt["km"] - cutoff_km), 1),
        "e": pt["ele"],
        "m": pt["m"],
    }
    for pt in elev_log[start_idx:]
]

nz_tz = ZoneInfo("Pacific/Auckland")

now_nz = datetime.now(nz_tz).strftime("%d %b %Y, %I:%M %p %Z")
latest_dt = datetime.fromisoformat(latest["time"].replace("Z", "+00:00")).astimezone(nz_tz)
latest_nz = latest_dt.strftime("%d %b %Y, %I:%M %p %Z")

COUNTRY_BOXES = [
    # Microstates & Small Nations (checked first)
    ("Singapore", 1.15, 1.48, 103.6, 104.1),
    ("Monaco", 43.72, 43.76, 7.40, 7.45),
    ("San Marino", 43.89, 43.99, 12.40, 12.52),
    ("Liechtenstein", 47.04, 47.27, 9.47, 9.64),
    ("Andorra", 42.42, 42.66, 1.41, 1.79),
    ("Luxembourg", 49.44, 50.18, 5.73, 6.53),
    ("Montenegro", 41.85, 43.56, 18.43, 20.36),
    ("Kosovo", 41.85, 43.27, 20.01, 21.79),
    ("North Macedonia", 40.85, 42.38, 20.45, 23.04),
    ("Albania", 39.64, 42.66, 19.26, 21.06),
    ("Slovenia", 45.42, 46.88, 13.38, 16.61),
    ("Belgium", 49.49, 51.51, 2.54, 6.41),
    ("Netherlands", 50.75, 53.56, 3.35, 7.23),
    ("Switzerland", 45.81, 47.81, 5.95, 10.50),
    ("Moldova", 45.46, 48.49, 26.61, 30.16),
    ("Armenia", 38.84, 41.30, 43.44, 46.63),
    ("Azerbaijan", 38.39, 41.91, 44.76, 50.62),
    ("Georgia", 41.05, 43.59, 40.00, 46.72),
    ("Bosnia and Herzegovina", 42.55, 45.28, 15.72, 19.62),
    ("Croatia", 42.39, 46.55, 13.49, 19.45),
    ("Slovakia", 47.73, 49.61, 16.83, 22.57),
    ("Denmark", 54.55, 57.76, 8.07, 15.20),
    ("Czechia", 48.55, 51.06, 12.09, 18.86),
    ("Austria", 46.37, 49.02, 9.53, 17.16),
    ("Hungary", 45.73, 48.59, 16.11, 22.90),
    ("Serbia", 42.23, 46.19, 18.81, 23.01),
    ("Bulgaria", 41.23, 44.22, 22.35, 28.61),
    ("Greece", 34.80, 41.75, 19.37, 29.65),
    ("Nepal", 26.34, 30.45, 80.05, 88.20),
    ("Kyrgyzstan", 39.17, 43.27, 69.25, 80.28),
    ("Tajikistan", 36.67, 41.05, 67.38, 75.15),
    ("Thailand", 5.61, 20.47, 97.34, 105.64),
    ("Laos", 13.90, 22.51, 100.40, 107.64),
    ("Cambodia", 10.35, 14.69, 102.33, 107.63),
    ("Romania", 43.61, 48.27, 20.26, 29.72),
    ("United Kingdom", 49.86, 60.86, -8.65, 1.77),
    ("Ireland", 51.42, 55.44, -10.48, -5.99),
    ("Poland", 49.00, 54.84, 14.12, 24.15),
    ("Italy", 36.64, 47.10, 6.62, 18.52),
    ("Germany", 47.27, 55.06, 5.86, 15.05),
    ("Vietnam", 8.40, 23.39, 102.14, 109.47),
    ("Malaysia", 0.85, 7.36, 99.64, 119.27),
    ("Uzbekistan", 37.17, 45.59, 55.99, 73.15),
    ("Turkmenistan", 35.13, 42.80, 52.44, 66.68),
    ("France", 41.33, 51.09, -5.14, 9.56),
    ("Spain", 36.00, 43.79, -9.30, 4.33),
    ("Myanmar", 9.78, 28.55, 92.17, 101.17),
    ("Pakistan", 23.69, 37.09, 60.87, 77.84),
    ("Turkey", 35.81, 42.11, 25.66, 44.82),
    ("Iran", 25.06, 39.78, 44.03, 63.33),
    ("New Zealand", -47.30, -34.39, 166.40, 178.58),
    ("Kazakhstan", 40.56, 55.45, 46.49, 87.32),
    ("India", 6.75, 35.51, 68.11, 97.40),
    ("Australia", -43.65, -10.68, 113.15, 153.64),
    ("China", 18.16, 53.56, 73.50, 134.78),
]

COUNTRY_CODES = {
    "New Zealand": "nz",
    "Australia": "au",
    "Malaysia": "my",
    "Thailand": "th",
    "Singapore": "sg",
    "Laos": "la",
    "Cambodia": "kh",
    "Vietnam": "vn",
    "Myanmar": "mm",
    "China": "cn",
    "India": "in",
    "Nepal": "np",
    "Pakistan": "pk",
    "Kazakhstan": "kz",
    "Kyrgyzstan": "kg",
    "Tajikistan": "tj",
    "Uzbekistan": "uz",
    "Turkmenistan": "tm",
    "Iran": "ir",
    "Azerbaijan": "az",
    "Armenia": "am",
    "Georgia": "ge",
    "Turkey": "tr",
    "Greece": "gr",
    "Bulgaria": "bg",
    "North Macedonia": "mk",
    "Albania": "al",
    "Montenegro": "me",
    "Kosovo": "xk",
    "Serbia": "rs",
    "Bosnia and Herzegovina": "ba",
    "Croatia": "hr",
    "Slovenia": "si",
    "Romania": "ro",
    "Moldova": "md",
    "Hungary": "hu",
    "Slovakia": "sk",
    "Czechia": "cz",
    "Poland": "pl",
    "Austria": "at",
    "Italy": "it",
    "San Marino": "sm",
    "Switzerland": "ch",
    "Liechtenstein": "li",
    "Germany": "de",
    "Denmark": "dk",
    "Netherlands": "nl",
    "Belgium": "be",
    "Luxembourg": "lu",
    "France": "fr",
    "Monaco": "mc",
    "Andorra": "ad",
    "Spain": "es",
    "Ireland": "ie",
    "United Kingdom": "gb",
}

BOX_BY_NAME = {c[0]: c for c in COUNTRY_BOXES}
visited_countries = []
curr_country = None

for p in clean_points:
  la, lo = p["lat"], p["lon"]

  # Mekong border override at Chiang Khong / Huay Xai (east of river = Laos)
  if 20.22 <= la <= 20.47 and 100.43 <= lo <= 105.64:
    matched = "Laos"
  else:
    matched = None
    # Stay sticky to the current country while coordinates remain inside its bounds
    if curr_country and curr_country in BOX_BY_NAME:
      _, la1, la2, lo1, lo2 = BOX_BY_NAME[curr_country]
      if la1 <= la <= la2 and lo1 <= lo <= lo2:
        matched = curr_country

    if not matched:
      for cname, la1, la2, lo1, lo2 in COUNTRY_BOXES:
        if la1 <= la <= la2 and lo1 <= lo <= lo2:
          matched = cname
          break

  if matched:
    curr_country = matched
    if matched not in visited_countries:
      visited_countries.append(matched)

if live_weather and live_weather.get("loc") and "," in live_weather["loc"]:
  live_c = live_weather["loc"].split(",")[-1].strip()
  if live_c in COUNTRY_CODES and live_c not in visited_countries:
    visited_countries.append(live_c)

countries_count = max(1, len(visited_countries))
flagged_countries = [
    f'<span style="white-space:nowrap"><img src="https://flagcdn{dot}com/w20/{COUNTRY_CODES[c]}{dot}png" alt="{c}" style="width:14px;height:10px;vertical-align:-1px;margin-right:3px;border-radius:1px;box-shadow:0 0 1px rgba(0,0,0,0.3)">{c}</span>'
    if c in COUNTRY_CODES
    else c
    for c in (visited_countries or ["New Zealand"])
]
countries_list_str = ", ".join(flagged_countries)

for t in transits:
  if t["mode"] == "plane" and len(t["coords"]) >= 2:
    curved = []
    for hop in range(len(t["coords"]) - 1):
      lat1, lon1 = t["coords"][hop]
      lat2, lon2 = t["coords"][hop + 1]
      dlat, dlon = lat2 - lat1, lon2 - lon1
      span = math.hypot(dlat, dlon)
      if span > 0.01:
        plat, plon = -dlon / span, dlat / span
        if plat < 0 or (abs(plat) < 0.2 and plon < 0):
          plat, plon = -plat, -plon
        bow = span * 0.14
        ctrl_lat = (lat1 + lat2) / 2.0 + plat * bow
        ctrl_lon = (lon1 + lon2) / 2.0 + plon * bow
        steps = max(24, min(64, int(haversine_km(lat1, lon1, lat2, lon2) // 50)))
        for step in range(steps + (1 if hop == len(t["coords"]) - 2 else 0)):
          f = step / steps
          inv = 1.0 - f
          la = inv * inv * lat1 + 2.0 * inv * f * ctrl_lat + f * f * lat2
          lo = inv * inv * lon1 + 2.0 * inv * f * ctrl_lon + f * f * lon2
          curved.append([round(la, 5), round(lo, 5)])
      else:
        if hop == 0:
          curved.append([lat1, lon1])
        curved.append([lat2, lon2])
    if len(curved) > 2:
      t["coords"] = curved
      t["mid"] = curved[len(curved) // 2]

TRIP_DATA = {
    "is_live": is_live,
    "worker_url": WORKER_URL,
    "weather": live_weather,
    "last_event": latest.get("event", ""),
    "checked_at": now_nz,
    "latest_nz": latest_nz,
    "cycle_km": round(cycle_km, 2),
    "current_session_km": round(session_cycle_km, 2),
    "current_travel_km": round(session_travel_km, 2),
    "current_session_hrs": round(session_hrs, 2),
    "transit_km": round(transit_km, 1),
    "world_total_km": round(world_total_km, 2),
    "mode_km": {k: round(v, 1) for k, v in mode_km.items()},
    "count": len(clean_points),
    "start": {k: v for k, v in clean_points[0].items() if k != "dt"},
    "latest": {k: v for k, v in latest.items() if k != "dt"},
    "cycle_segments": cycle_segments,
    "transits": transits,
    "stops": stops,
    "countries": countries_count,
    "countries_list": countries_list_str,
    "visited_countries": visited_countries or ["New Zealand"],
    "country_isos": [COUNTRY_CODES[c].upper() for c in (visited_countries or ["New Zealand"]) if c in COUNTRY_CODES],
    "waypoints": waypoints,
    "min_hrs": MIN_STOP_HOURS,
    "elev_profile": elev_50,
}
print(
    f"✅ Live: {is_live} | Weather: {live_weather} | Cycled:"
    f" {TRIP_DATA['cycle_km']} km"
)

import json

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
      "bike": "rgba(2,132,199,.18)",
      "car": "rgba(249,115,22,.22)",
      "train": "rgba(236,72,153,.22)",
      "boat": "rgba(13,148,136,.22)",
      "plane": "rgba(139,92,246,.22)",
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
  const clkEl = document.getElementById('loc-clock');
  if (clkEl && data.weather && data.weather.tz) {
    const tzLabel = data.weather.tz_abbr || data.weather.tz;
    const updClk = () => {
      const now = new Date();
      const tStr = now.toLocaleTimeString([], {timeZone: data.weather.tz, hour: '2-digit', minute: '2-digit'});
      const locMs = new Date(now.toLocaleString('en-US', {timeZone: data.weather.tz})).getTime();
      const nzMs = new Date(now.toLocaleString('en-US', {timeZone: 'Pacific/Auckland'})).getTime();
      const diffHrs = Math.round(((locMs - nzMs) / 3600000) * 2) / 2;
      const diffStr = diffHrs === 0 ? ' (same as NZ)' : ' (' + (diffHrs > 0 ? '+' : '') + diffHrs + (Math.abs(diffHrs) === 1 ? ' hr NZ)' : ' hrs NZ)');
      clkEl.textContent = '🕒 ' + tStr + ' ' + tzLabel + diffStr;
    };
    updClk();
    setInterval(updClk, 30000);
  }
  const pf=data.elev_profile||[],svg=document.getElementById('esvg'),edot=document.getElementById('edot'),me={bike:'🚴',car:'🚗',train:'🚆',boat:'⛴️',plane:'✈️'};
  if(pf.length>1&&edot){
    const W=246,H=56,pd=4,mn=Math.min(...pf.map(p=>p.e)),mx=Math.max(...pf.map(p=>p.e)),sp=Math.max(10,mx-mn),md=Math.max(1,pf[pf.length-1].d);
    const pts=pf.map(p=>[(p.d/md)*W,H-pd-((p.e-mn)/sp)*(H-pd*2),p]);
    const ns='http://www'+dot+'w3'+dot+'org/2000/svg';
    [[Math.round(mx)+'m',11],[Math.round(mn)+'m',H-3]].forEach(([txt,y])=>{
      const t=document.createElementNS(ns,'text');
      t.setAttribute('x','4');t.setAttribute('y',y);
      t.setAttribute('font-size','9');t.setAttribute('font-weight','600');
      t.setAttribute('fill','#94a3b8');t.setAttribute('stroke','#fff');
      t.setAttribute('stroke-width','2.5');t.setAttribute('paint-order','stroke');
      t.textContent=txt;
      svg.insertBefore(t,edot);
    });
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
    const ico=(em,sz,bg)=>L.divIcon({html:'<div style="font-size:'+sz+'px;line-height:1;background:'+bg+';border-radius:50%;width:'+(sz+10)+'px;height:'+(sz+10)+'px;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 6px rgba(0,0,0,.35);border:2px solid #fff">'+em+'</div>',className:'',iconSize:[sz+10,sz+10],iconAnchor:[(sz+10)/2,(sz+10)/2]});
    const ms={plane:{c:'#8b5cf6',b:'#ede9fe'},boat:{c:'#0d9488',b:'#ccfbf1'},train:{c:'#ec4899',b:'#fce7f3'},car:{c:'#f97316',b:'#ffedd5'}};
    const st=L.tileLayer('https://server'+dot+'arcgisonline'+dot+'com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}',{attribution:'Esri',maxZoom:19});
    const sat=L.tileLayer('https://server'+dot+'arcgisonline'+dot+'com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',{attribution:'Esri',maxZoom:19});
    const map=L.map('cmap',{center:[data.latest.lat,data.latest.lon],zoom:6,layers:[st]});
    const stopGrp=L.layerGroup().addTo(map),trnGrp=L.layerGroup().addTo(map);
    const stopPins=L.layerGroup(),trnPins=L.layerGroup();
    const LocateBtn = L.Control.extend({
  options: { position: 'topleft' },
      onAdd: function() {
        const div = L.DomUtil.create('div', 'leaflet-bar leaflet-control tdp-loc-ctrl');
        div.style.display = 'flex';
        div.style.flexDirection = 'column';
        const globeSvg = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>';
        const targetSvg = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="7"/><line x1="12" y1="2" x2="12" y2="22"/><line x1="2" y1="12" x2="22" y2="12"/></svg>';
        const styleBtn = (el, svg, title) => {
          el.href = '#';
          el.title = title;
          el.innerHTML = svg;
          el.style.display = 'flex';
          el.style.alignItems = 'center';
          el.style.justifyContent = 'center';
        };
        const fitBtn = L.DomUtil.create('a', '', div);
        styleBtn(fitBtn, globeSvg, 'Zoom to Full Trip');
        const btn = L.DomUtil.create('a', '', div);
        styleBtn(btn, targetSvg, 'Zoom to Latest Position');
        L.DomEvent.disableClickPropagation(div);
        L.DomEvent.on(fitBtn, 'click', function(e) {
          L.DomEvent.preventDefault(e);
          const allPts = [...b, ...liveTail.getLatLngs()];
          if (allPts.length) {
            const isMobile = window.innerWidth <= 640;
            map.fitBounds(allPts, isMobile
              ? { padding: [35, 35] }
              : { paddingTopLeft: L.point(40, 40), paddingBottomRight: L.point(360, 40) }
            );
          }
        });
        L.DomEvent.on(btn, 'click', function(e) {
          L.DomEvent.preventDefault(e);
          map.flyTo(latestMarker.getLatLng(), 13, { duration: 1.2 });
        });
        return div;
      }
    });
    new LocateBtn().addTo(map);
    L.control.layers({'Street':st,'Satellite':sat},{'⛺ Rest Stops':stopGrp,'✈️⛴️🚆🚗 Transit Legs':trnGrp},{position:'topleft',collapsed:false}).addTo(map);
    const b=[];
    data.cycle_segments.forEach(s=>{if(s.length){L.polyline(s,{color:'#0284c7',weight:4}).addTo(map);s.forEach(p=>b.push(p));}});
    const fmtTZ = (dObj, tz) => {
      const opts = {day:'2-digit',month:'short',hour:'2-digit',minute:'2-digit',hour12:true,timeZoneName:'short'};
      if (tz) opts.timeZone = tz;
      const p = new Intl.DateTimeFormat('en-GB', opts).formatToParts(dObj).reduce((a,x)=>(a[x.type]=x.value,a),{});
      return `${p.day} ${p.month}, ${p.hour}:${p.minute} ${(p.dayPeriod||'').toUpperCase()} ${p.timeZoneName}`;
    };
    const fmtDualTime = (iso, lbl) => {
      const dObj = new Date(iso);
      const userTz = Intl.DateTimeFormat().resolvedOptions().timeZone;
      const riderTz = data.weather && data.weather.tz;
      const userStr = fmtTZ(dObj, null);
      const prefix = lbl ? `<b>${lbl}:</b><br>` : '';
      if (!riderTz || riderTz === userTz) return `${prefix}${userStr}`;
      return `${prefix}Local time: ${fmtTZ(dObj, riderTz)}<br>Your time: ${userStr}`;
    };
    const fmtDur=h=>{const m=Math.round((h||0)*60),d=Math.floor(m/1440),hr=Math.floor((m%1440)/60),mn=m%60;return (d?d+'d ':'')+hr+'h '+mn+'m';};
    data.transits.forEach(t=>{
      const cf=ms[t.mode]||ms.plane;
      L.polyline(t.coords,{color:cf.c,weight:3.5,dashArray:'8,8',opacity:.9}).addTo(trnGrp);
      t.coords.forEach(p=>b.push(p));
      L.marker(t.mid,{icon:ico(t.emoji,15,cf.b)}).addTo(trnPins).bindPopup('<b>'+t.emoji+' '+t.label+'</b><br>'+t.km.toLocaleString()+' km');
      if(t.mode==='plane'&&t.coords.length>=2){
        const dep=t.coords[0],arr=t.coords[t.coords.length-1];
        const fltHrs=(t.dep_time&&t.arr_time)?Math.max(0,(new Date(t.arr_time)-new Date(t.dep_time))/3600000):0;
        const distLine='<br>Distance: <b>'+t.km.toLocaleString()+' km</b>';
        const durLine=fltHrs>0?'<br>Duration: <b>'+fmtDur(fltHrs)+'</b>':'';
        L.marker(dep,{icon:ico('🛫',14,cf.b)}).addTo(trnPins).bindPopup('<b>🛫 Flight Departure</b>'+distLine+durLine+(t.dep_time?'<br>'+fmtDualTime(t.dep_time):'')+'<br>'+lnk(dep[0],dep[1]));
        L.marker(arr,{icon:ico('🛬',14,cf.b)}).addTo(trnPins).bindPopup('<b>🛬 Flight Arrival</b>'+distLine+durLine+(t.arr_time?'<br>'+fmtDualTime(t.arr_time):'')+'<br>'+lnk(arr[0],arr[1]));
      }
      if(t.mode==='train'&&t.coords.length>=2){
        const dep=t.coords[0],arr=t.coords[t.coords.length-1];
        const trnHrs=(t.dep_time&&t.arr_time)?Math.max(0,(new Date(t.arr_time)-new Date(t.dep_time))/3600000):0;
        const distLine='<br>Distance: <b>'+t.km.toLocaleString()+' km</b>';
        const durLine=trnHrs>0?'<br>Duration: <b>'+fmtDur(trnHrs)+'</b>':'';
        L.marker(dep,{icon:ico('🚉',14,cf.b)}).addTo(trnPins).bindPopup('<b>🚉 Train Departure</b>'+distLine+durLine+(t.dep_time?'<br>'+fmtDualTime(t.dep_time):'')+'<br>'+lnk(dep[0],dep[1]));
        L.marker(arr,{icon:ico('🚉',14,cf.b)}).addTo(trnPins).bindPopup('<b>🚉 Train Arrival</b>'+distLine+durLine+(t.arr_time?'<br>'+fmtDualTime(t.arr_time):'')+'<br>'+lnk(arr[0],arr[1]));
      }
    });
    L.circleMarker([data.start.lat,data.start.lon],{radius:8,fillColor:'#16a34a',color:'#fff',weight:2.5,fillOpacity:1}).addTo(map).bindPopup('<b>🟢 Trip Start — Wellington Airport</b><br>'+new Date(data.start.time).toLocaleString('en-GB',{timeZone:'Pacific/Auckland',day:'2-digit',month:'short',year:'numeric',hour:'2-digit',minute:'2-digit',hour12:true,timeZoneName:'short'})+'<br>'+lnk(data.start.lat,data.start.lon));
    data.stops.forEach(s=>L.marker([s.lat,s.lon],{icon:ico('⛺',15,'#f3e8ff')}).addTo(stopPins).bindPopup('<b>⛺ Stop #'+s.num+' ('+fmtDur(s.hrs)+')</b><br>Travel Time: <b>'+fmtDur(s.travel_hrs||0)+'</b><br>Travel Distance: <b>'+(s.travel_km??s.session_km).toFixed(1)+' km</b><br>Cycle Distance: <b>'+s.session_km.toFixed(1)+' km</b><br>'+fmtDualTime(s.arr,'Arrival')+'<br>'+fmtDualTime(s.dep,'Departure')+'<br>'+lnk(s.lat,s.lon)));
    const mkLatestIco = live => L.divIcon({html:'<div style="font-size:20px;line-height:1;background:'+(live?'#dcfce7':'#fee2e2')+';border-radius:50%;width:32px;height:32px;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 6px rgba(0,0,0,.35);'+(live?'border:2.5px solid #16a34a;animation:tdpRadar 1.8s infinite;':'border:2px solid #fff;')+'">'+(live?'🚴':'😴')+'</div>',className:'',iconSize:[32,32],iconAnchor:[16,16]});
    const sKm = data.current_session_km || 0, tKm = data.current_travel_km ?? sKm, tHrs = data.current_session_hrs || 0;
    const fmtNZ = dObj => {
      const p = new Intl.DateTimeFormat('en-NZ', {timeZone:'Pacific/Auckland',day:'2-digit',month:'short',year:'numeric',hour:'2-digit',minute:'2-digit',hour12:true,timeZoneName:'short'}).formatToParts(dObj).reduce((a,x)=>(a[x.type]=x.value,a),{});
      return `${p.day} ${p.month} ${p.year}, ${p.hour}:${p.minute} ${(p.dayPeriod||'').toUpperCase()} ${p.timeZoneName}`;
    };
    const latestMarker = L.marker([data.latest.lat,data.latest.lon],{icon:mkLatestIco(data.is_live),zIndexOffset:1000}).addTo(map).bindPopup('<b>'+(data.is_live?'🚴':'😴')+' Latest Position</b><br>Travel Time: <b>'+fmtDur(tHrs)+'</b><br>Travel Distance: <b>'+tKm.toFixed(1)+' km</b><br>Cycle Distance: <b>'+sKm.toFixed(1)+' km</b><br>'+fmtDualTime(data.latest.time)+'<br>'+lnk(data.latest.lat,data.latest.lon));
    const liveTail = L.polyline([],{color:'#0284c7',weight:4}).addTo(map);

    async function checkLiveGarmin(){
      if(!data.worker_url) return;
      try {
        const res = await fetch(data.worker_url + '?d1=' + encodeURIComponent(data.latest.time) + '&t=' + Date.now());
        if(!res.ok) return;
        const xml = new DOMParser().parseFromString(await res.text(), 'text/xml');
        const pms = Array.from(xml.getElementsByTagName('Placemark'));
        const newPts = [];
        for(const pm of pms){
          const wEl = pm.getElementsByTagName('when')[0];
          const cEl = pm.getElementsByTagName('coordinates')[0];
          if(!wEl || !cEl) continue;
          const tStr = wEl.textContent.trim();
          const [lon, lat] = cEl.textContent.trim().split(',').map(Number);
          if(new Date(tStr) > new Date(data.latest.time)) newPts.push({time: tStr, lat, lon});
        }
        newPts.sort((a,b) => new Date(a.time) - new Date(b.time));
        const footEl = document.getElementById('foot-ts');
        let pinNz = data.latest_nz;
        if(newPts.length){
          const newest = newPts[newPts.length - 1];
          const allPts = [{lat: data.latest.lat, lon: data.latest.lon, time: data.latest.time}, ...newPts];
          let liveCycleKm = sKm, liveTravelKm = tKm, liveHrs = tHrs;
          for(let i=1; i<allPts.length; i++){
            const hrsGap = (new Date(allPts[i].time) - new Date(allPts[i-1].time)) / 3600000;
            const R=6371, dLa=(allPts[i].lat-allPts[i-1].lat)*Math.PI/180, dLo=(allPts[i].lon-allPts[i-1].lon)*Math.PI/180;
            const a=Math.sin(dLa/2)**2 + Math.cos(allPts[i-1].lat*Math.PI/180)*Math.cos(allPts[i].lat*Math.PI/180)*Math.sin(dLo/2)**2;
            const stepKm = R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
            if (hrsGap >= data.min_hrs && stepKm < 15.0) { liveCycleKm = 0; liveTravelKm = 0; liveHrs = 0; }
            else { liveCycleKm += stepKm; liveTravelKm += stepKm; liveHrs += hrsGap; }
          }
          const oldLatestLatLng = latestMarker.getLatLng();
          latestMarker.setLatLng([newest.lat, newest.lon]);
          latestMarker.setIcon(mkLatestIco(true));
          liveTail.setLatLngs(allPts.map(p => [p.lat, p.lon]));
          document.getElementById('gbtn').href = gm + newest.lat + ',' + newest.lon;
          pinNz = fmtNZ(new Date(newest.time));
          latestMarker.setPopupContent('<b>🚴 Latest Position (Live)</b><br>Travel Time: <b>'+fmtDur(liveHrs)+'</b><br>Travel Distance: <b>'+liveTravelKm.toFixed(1)+' km</b><br>Cycle Distance: <b>'+liveCycleKm.toFixed(1)+' km</b><br>'+fmtDualTime(newest.time)+'<br>'+lnk(newest.lat, newest.lon));
          if (!sessionStorage.getItem('tdp_view') || map.getCenter().distanceTo(oldLatestLatLng) < 500) {
            sessionStorage.removeItem('tdp_view');
            map.panTo([newest.lat, newest.lon]);
          }
        }
        if(footEl) footEl.innerHTML = 'Last pin: ' + pinNz + '<br>Last checked: ' + fmtNZ(new Date());
      } catch(e) {}
    }
    checkLiveGarmin();
    setInterval(checkLiveGarmin, 120000);
    
        let countryLayer = null, countryLoading = false;
    window.tdpToggleCountries = async function() {
      const el = document.getElementById('tdp-cbanner');
      if (!el) return;
      const show = el.style.display === 'none';
      el.style.display = show ? 'block' : 'none';
      if (!show) {
        if (countryLayer && map.hasLayer(countryLayer)) map.removeLayer(countryLayer);
        return;
      }
      if (countryLayer) {
        if (!map.hasLayer(countryLayer)) { countryLayer.addTo(map); countryLayer.bringToBack(); }
        return;
      }
      if (countryLoading) return;
      countryLoading = true;
      try {
        const url = 'https://cdn'+dot+'jsdelivr'+dot+'net/gh/nvkelso/natural-earth-vector@master/geojson/ne_50m_admin_0_countries'+dot+'geojson';
        const res = await fetch(url);
        if (res.ok) {
          const geo = await res.json();
          const isos = new Set((data.country_isos || []).map(x => x.toUpperCase()));
          const names = new Set((data.visited_countries || []).map(x => x.toLowerCase()));
          const matched = {
            type: 'FeatureCollection',
            features: (geo.features || []).filter(f => {
              const p = f.properties || {};
              const a2 = (p.ISO_A2 || p.ISO_A2_EH || '').toUpperCase();
              const nm = (p.NAME || p.ADMIN || p.SOVEREIGNT || '').toLowerCase();
              return (a2 && a2 !== '-99' && isos.has(a2)) || names.has(nm);
            })
          };
          countryLayer = L.geoJSON(matched, {
            style: { color: '#0284c7', weight: 2, opacity: 0.85, fillColor: '#0284c7', fillOpacity: 0.16 },
            onEachFeature: (f, lyr) => {
              const p = f.properties || {};
              lyr.bindTooltip(p.NAME || p.ADMIN || '', { sticky: true });
            }
          });
          if (el.style.display !== 'none') {
            countryLayer.addTo(map);
            countryLayer.bringToBack();
          }
        }
      } catch (e) {}
      countryLoading = false;
    };

      function syncPins(){
      const zOk=map.getZoom()>=7;
      if(zOk&&map.hasLayer(stopGrp)){if(!map.hasLayer(stopPins))map.addLayer(stopPins);}else if(map.hasLayer(stopPins))map.removeLayer(stopPins);
      if(zOk&&map.hasLayer(trnGrp)){if(!map.hasLayer(trnPins))map.addLayer(trnPins);}else if(map.hasLayer(trnPins))map.removeLayer(trnPins);
    }
    map.on('zoomend overlayadd overlayremove',syncPins);
    const savedView = sessionStorage.getItem('tdp_view');
    if (savedView) {
      const v = JSON.parse(savedView);
      map.setView([v.lat, v.lng], v.zoom);
    } else if (b.length) {
      const isMobile = window.innerWidth <= 640;
      map.fitBounds(b, isMobile
        ? { padding: [35, 35] }
        : { paddingTopLeft: L.point(40, 40), paddingBottomRight: L.point(360, 40) }
      );
    }
    map.on('moveend zoomend', function() {
      const c = map.getCenter();
      sessionStorage.setItem('tdp_view', JSON.stringify({lat: c.lat, lng: c.lng, zoom: map.getZoom()}));
    });
    syncPins();
  };
  document.head.appendChild(js);
})();""".replace("__PAY__", payload)

print("✅ Helpers ready")

import json

d = TRIP_DATA
mk = d['mode_km']
w = d.get('weather')
lt = chr(60)
svg_inner, elev_rng = build_elev_svg(d['elev_profile'])
js_code = build_map_js(json.dumps(d))
if d['is_live']:
  dot_s = 'background:#16a34a;'
  pill_style = 'background:#f0fdf4;border:1px solid #bbf7d0;color:#14532d;'
else:
  dot_s = 'background:#ef4444;'
  pill_style = 'background:#fef2f2;border:1px solid #fecaca;color:#7f1d1d;'

css_anim = (
    "@keyframes tdpPulse{0%,100%{opacity:1;transform:scale(1)}"
    "50%{opacity:0.3;transform:scale(0.85)}}"
    "@keyframes tdpRadar{0%{box-shadow:0 0 0 0 rgba(22,163,74,0.75)}"
    "70%{box-shadow:0 0 0 14px rgba(22,163,74,0)}"
    "100%{box-shadow:0 0 0 0 rgba(22,163,74,0)}}"
    ".leaflet-top.leaflet-left{display:flex!important;flex-direction:row!important;align-items:flex-start!important;gap:8px!important;padding:10px!important;}"
    ".leaflet-top.leaflet-left .leaflet-control{margin:0!important;box-sizing:border-box!important;}"
    ".leaflet-control-zoom{order:1!important;height:64px!important;display:flex!important;flex-direction:column!important;}"
    ".leaflet-control-zoom a{width:30px!important;height:31px!important;line-height:30px!important;}"
    ".tdp-loc-ctrl{order:2!important;height:64px!important;display:flex!important;flex-direction:column!important;}"
    ".tdp-loc-ctrl a{width:30px!important;height:31px!important;line-height:30px!important;font-size:17px!important;font-weight:700!important;text-align:center!important;display:block!important;padding:0!important;}"
    ".leaflet-control-layers{order:3!important;height:64px!important;padding:4px 10px!important;display:flex!important;align-items:center!important;transform:none!important;}"
    ".leaflet-control-layers-list{display:grid!important;grid-template-columns:auto auto!important;gap:2px 12px!important;align-items:center!important;font-size:11.5px!important;line-height:1.2!important;}"
    ".leaflet-control-layers-separator{display:none!important;}"
    ".leaflet-control-layers label{margin:0!important;display:flex!important;align-items:center!important;gap:4px!important;white-space:nowrap!important;}"
    "@media(max-width:640px){"
    "#tdp-wrap{display:flex!important;flex-direction:column!important;height:100%!important;}"
    "#cmap{height:60%!important;width:100%!important;flex-shrink:0!important;}"
    "#tdp-card{position:relative!important;top:auto!important;bottom:auto!important;left:auto!important;right:auto!important;"
    "width:100%!important;box-sizing:border-box!important;height:40%!important;overflow-y:scroll!important;-webkit-overflow-scrolling:touch!important;"
    "transform:none!important;border-radius:0!important;box-shadow:0 -4px 12px rgba(0,0,0,0.1)!important;padding:12px!important;"
    "scrollbar-width:thin!important;scrollbar-color:#94a3b8 #f1f5f9!important;}"
    "#tdp-card::-webkit-scrollbar{width:6px!important;display:block!important;}"
    "#tdp-card::-webkit-scrollbar-track{background:#f1f5f9!important;}"
    "#tdp-card::-webkit-scrollbar-thumb{background:#94a3b8!important;border-radius:99px!important;}}"
)

loc_top = ''
weather_inner = ''
if d['is_live'] and w:
  loc_label = (
      w.get('loc') or f"{d['latest']['lat']:.2f}, {d['latest']['lon']:.2f}"
  )
  loc_top = (
      f'{lt}div style="margin-top:12px;font-size:10.5px;font-weight:700;color:#15803d;line-height:1.45">'
      f'{lt}div id="loc-clock" style="color:#166534">{lt}/div>'
      f'{lt}div>📍 {loc_label}{lt}/div>'
      f'{lt}/div>'
  )
  fc_rows = ''.join([
      f'{lt}div style="display:flex;justify-content:space-between;align-items:center;background:rgba(255,255,255,0.65);border-radius:6px;padding:3px 8px;font-size:10.5px;color:#14532d">'
      f'{lt}span style="font-weight:700;width:38px">{f["day"]}{lt}/span>{lt}span style="font-size:13px;line-height:1">{f["icon"]}{lt}/span>'
      f'{lt}span style="font-weight:800">{f["max"]}°{lt}span style="font-weight:500;color:#15803d">/{f["min"]}°{lt}/span>{lt}/span>'
      f'{lt}span style="font-weight:700;color:#166534">💨 {f["wind"]} km/h{lt}/span>{lt}/div>'
      for f in w.get('forecast', list())
  ])
  fc_wrap = (
      f'{lt}div style="display:flex;flex-direction:column;gap:3px;border-top:1px dashed #bbf7d0;margin-top:6px;padding-top:6px">{fc_rows}{lt}/div>'
      if fc_rows
      else ''
  )
  weather_inner = (
      f'{lt}div style="border-top:1px solid #bbf7d0;margin-top:7px;padding-top:6px">'
      f'{lt}div style="font-size:8.5px;text-transform:uppercase;color:#16a34a;font-weight:700;margin-bottom:3px;letter-spacing:0.03em">Live Weather{lt}/div>'
      f'{lt}div style="display:flex;justify-content:space-between;align-items:center;font-size:12px;color:#14532d">'
      f'{lt}span style="display:flex;align-items:center;gap:5px">{lt}span style="font-size:15px;line-height:1">{w["icon"]}{lt}/span>{lt}b style="font-size:13px">{w["temp"]}°C{lt}/b> {lt}span style="font-size:11px;color:#166534">({w["desc"]}){lt}/span>{lt}/span>'
      f'{lt}span style="font-weight:800;font-size:12px">💨 {w["wind"]} km/h {w["dir"]}{lt}/span>{lt}/div>{fc_wrap}{lt}/div>'
  )
elif not d['is_live']:
  weather_inner = (
      f'{lt}div style="border-top:1px solid #fecaca;margin-top:8px;padding-top:7px;display:flex;align-items:center;justify-content:center;gap:6px;font-size:12.5px;font-weight:700;color:#991b1b">'
      f'{lt}span>Off ta bed 🛌 for some good kip 💤{lt}/span>'
      f'{lt}/div>'
  )

html = f"""
{lt}style>{css_anim}{lt}/style>
{lt}div id="tdp-wrap" style="position:relative;width:100%;height:895px;border-radius:12px;overflow:hidden;border:1px solid #cbd5e1;font-family:sans-serif">
  {lt}div id="cmap" style="width:100%;height:100%;z-index:1">{lt}/div>
  {lt}div id="tdp-card" style="position:absolute;top:14px;right:14px;z-index:1000;background:rgba(255,255,255,0.96);padding:14px;border-radius:12px;box-shadow:0 6px 20px rgba(0,0,0,0.15);width:285px;transform:scale(1.2);transform-origin:top right">
    {lt}div title="Status: {d['last_event']}" style="{pill_style}border-radius:14px;padding:10px 12px;margin-bottom:18px">
      {lt}div style="font-size:14px;font-weight:800;display:flex;align-items:center;justify-content:center;gap:8px;letter-spacing:-0.01em">
        {lt}span style="height:10px;width:10px;border-radius:50%;display:inline-block;flex-shrink:0;{dot_s}">{lt}/span>{lt}span>Tour De Phil - Cycle Tracker{lt}/span>
      {lt}/div>{loc_top}{weather_inner}
    {lt}/div>
    {lt}div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:18px">
      {lt}div>{lt}div style="font-size:26px;font-weight:800;color:#0f172a;line-height:1.1">{d['cycle_km']:,.2f} km{lt}/div>{lt}div style="font-size:9.5px;color:#64748b;text-transform:uppercase;margin-top:3px;font-weight:600">Cycled Distance (Excl. Transit){lt}/div>{lt}/div>
      {lt}div style="font-size:44px;line-height:1;padding-left:6px">🚴{lt}/div>
    {lt}/div>
    {lt}div style="background:#eff6ff;border:1px solid #bfdbfe;border-radius:8px;padding:6px 10px;margin-bottom:8px;display:flex;justify-content:space-between;align-items:center">
      {lt}span style="font-size:10px;font-weight:700;color:#1e40af;text-transform:uppercase">🌍 World Total Travel{lt}/span>{lt}span style="font-size:13.5px;font-weight:800;color:#1e3a8a">{d['world_total_km']:,.2f} km{lt}/span>
    {lt}/div>
    {lt}div style="display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:4px;border-top:1px solid #e2e8f0;padding-top:7px;margin-bottom:7px;font-size:11.5px;text-align:center">
      {lt}div>{lt}b style="color:#0f172a">{round(d['latest']['ele'])} m{lt}/b>{lt}br>{lt}span style="font-size:8.5px;color:#64748b">LIVE ELEV{lt}/span>{lt}/div>
      {lt}div>{lt}b style="color:#7c3aed">{len(d['stops'])}{lt}/b>{lt}br>{lt}span style="font-size:8.5px;color:#64748b">CAMPS{lt}/span>{lt}/div>
      {lt}div onclick="if(window.tdpToggleCountries)window.tdpToggleCountries();" title="Tap to highlight visited countries" style="cursor:pointer;border-radius:6px;padding:1px 0;transition:background .15s" onmouseover="this.style.background='#f0f9ff'" onmouseout="this.style.background='transparent'">{lt}b style="color:#0284c7;text-decoration:underline dotted">{d['countries']}{lt}/b>{lt}br>{lt}span style="font-size:8.5px;color:#64748b">COUNTRIES{lt}/span>{lt}/div>
      {lt}div>{lt}b style="color:#475569">{d['transit_km']:,.1f} km{lt}/b>{lt}br>{lt}span style="font-size:8.5px;color:#64748b">TRANSIT{lt}/span>{lt}/div>
    {lt}/div>
    {lt}div id="tdp-cbanner" onclick="if(window.tdpToggleCountries)window.tdpToggleCountries();" style="display:none;background:#f0f9ff;border:1px solid #bae6fd;border-radius:7px;padding:5px 8px;margin-bottom:7px;font-size:10.5px;color:#0369a1;line-height:1.4;cursor:pointer">
      {lt}b>🌍 Countries Visited ({d['countries']}):{lt}/b> {d['countries_list']}
    {lt}/div>
    {lt}div style="display:grid;grid-template-columns:1fr 1fr;gap:3px 8px;background:#f8fafc;padding:5px 8px;border-radius:6px;font-size:11px;color:#334155;margin-bottom:7px">
      {lt}div>🚗 Car: {lt}b>{mk['car']:,.1f} km{lt}/b>{lt}/div>{lt}div>🚆 Train: {lt}b>{mk['train']:,.1f} km{lt}/b>{lt}/div>
      {lt}div>⛴️ Boat: {lt}b>{mk['boat']:,.1f} km{lt}/b>{lt}/div>{lt}div>✈️ Plane: {lt}b>{mk['plane']:,.1f} km{lt}/b>{lt}/div>
    {lt}/div>
    {lt}div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:6px 8px;margin-bottom:8px">
      {lt}div style="display:flex;justify-content:space-between;font-size:9.5px;color:#475569;margin-bottom:3px">{lt}span style="font-weight:700;text-transform:uppercase">📈 Last 50 km Elevation{lt}/span>{lt}span id="ehov" style="font-weight:700;color:#0284c7">--{lt}/span>{lt}/div>
      {lt}svg id="esvg" viewBox="0 0 246 56" style="width:100%;height:56px;display:block;overflow:visible;cursor:crosshair">{svg_inner}{lt}/svg>
    {lt}div style="display:flex;justify-content:space-between;font-size:9px;font-weight:600;color:#94a3b8;margin-top:2px">
      {lt}span>-50 km{lt}/span>
      {lt}span>Now{lt}/span>
    {lt}/div>
    {lt}/div>
    {lt}div style="font-size:10px;color:#475569;margin-bottom:8px;background:#f8fafc;padding:5px 8px;border-radius:6px;line-height:1.45">
      {lt}div>🟢 Start &nbsp; ⛺ Rest ({d['min_hrs']:.0f}h+) &nbsp; 🚴 Latest{lt}/div>
      {lt}div style="border-top:1px solid #e2e8f0;margin-top:3px;padding-top:3px">{lt}span style="color:#0284c7;font-weight:700">━━{lt}/span> Bike &nbsp;{lt}span style="color:#8b5cf6;font-weight:700">┅┅{lt}/span> ✈️ &nbsp;{lt}span style="color:#0d9488;font-weight:700">┅┅{lt}/span> ⛴️ &nbsp;{lt}span style="color:#ec4899;font-weight:700">┅┅{lt}/span> 🚆 &nbsp;{lt}span style="color:#f97316;font-weight:700">┅┅{lt}/span> 🚗{lt}/div>
    {lt}/div>
    {lt}a id="gbtn" href="#" target="_blank" style="display:block;text-align:center;background:#2563eb;color:#fff;text-decoration:none;font-weight:600;font-size:12px;padding:7px;border-radius:8px">Open Latest Pin in Google Maps ↗{lt}/a>
    {lt}div id="foot-ts" style="font-size:10px;color:#94a3b8;text-align:center;margin-top:4px;line-height:1.35">
      Last pin: {d['latest_nz']}{lt}br>
      Last checked: {d['checked_at']}
    {lt}/div>
{lt}/div>
{lt}script>{js_code}{lt}/script>"""
full_page = (
    '<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport"'
    ' content="width=device-width, initial-scale=1"><meta name="robots"'
    ' content="noindex, nofollow"><meta http-equiv="refresh"'
    ' content="300"><title>Tour De Phil - Cycle'
    ' Tracker</title><style>html,body,#tdp-wrap{margin:0;padding:0;width:100%;height:100%;overflow:hidden}</style></head><body>'
    f'{html.replace("height:895px", "height:100%")}</body></html>'
)

with open("index.html", "w", encoding="utf-8") as f:
  f.write(full_page)
print("✅ Saved index.html")

with open("status.json", "w", encoding="utf-8") as f:
  json.dump({"is_live": is_live, "updated_at": now_nz}, f, indent=2)
