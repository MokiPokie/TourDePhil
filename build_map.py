from datetime import datetime, timezone
import math
import xml.etree.ElementTree as ET
from global_land_mask import globe
from map_template import render_html
import requests

MAPSHARE_ID = "REDACTED"
START_DATE = "2026-11-20T00:00z"
PASSWORD = ""
MIN_STOP_HOURS = 6.0
ACTIVE_TIMEOUT_MINS = 60
FORCE_LIVE_TEST = False

MANUAL_OVERRIDES = [
    {"p1": (-37.79, 144.95), "p2": (-38.14, 144.36), "mode": "train", "emoji": "🚆", "label": "Train"},
]

dot = chr(46)
hosts = [f"inreach{dot}garmin{dot}com", f"share{dot}garmin{dot}com", f"au-inreach{dot}garmin{dot}com"]
URLS = [f"https://{h}/Feed/Share/{MAPSHARE_ID}?d1={START_DATE}" for h in hosts]

def haversine_km(lat1, lon1, lat2, lon2):
  R = 6371.0
  d_lat, d_lon = math.radians(lat2 - lat1), math.radians(lon2 - lon1)
  a = math.sin(d_lat / 2) ** 2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(d_lon / 2) ** 2
  return R * (2 * math.atan2(math.sqrt(a), math.sqrt(1 - a)))

def parse_iso(ts):
  return datetime.fromisoformat(ts.replace("Z", "+00:00"))

def check_override(lat1, lon1, lat2, lon2):
  for ov in MANUAL_OVERRIDES:
    if haversine_km(lat1, lon1, ov["p1"][0], ov["p1"][1]) < 15.0 and haversine_km(lat2, lon2, ov["p2"][0], ov["p2"][1]) < 15.0:
      return ov["mode"], ov["emoji"], ov["label"]
  return None

def is_open_water_crossing(lat1, lon1, lat2, lon2, seg_km, speed_kmh):
  if seg_km < 15.0 or speed_kmh < 18.0:
    return False
  return sum(1 for f in (0.2, 0.35, 0.5, 0.65, 0.8) if not globe.is_land(lat1 + (lat2 - lat1) * f, lon1 + (lon2 - lon1) * f)) >= 4

def classify_transit(km, speed_kmh, over_water, is_train_leg):
  if km > 300 or speed_kmh > 150:
    return "plane", "✈️", "Flight"
  elif over_water:
    return "boat", "⛴️", "Boat / Ferry"
  elif is_train_leg:
    return "train", "🚆", "Train"
  return "car", "🚗", "Car"

def fetch_live_weather(lat, lon):
  wmo_icons = {0: ("☀️", "Clear"), 1: ("🌤️", "Mostly Clear"), 2: ("⛅", "Partly Cloudy"), 3: ("☁️", "Overcast"), 45: ("🌫️", "Fog"), 48: ("🌫️", "Rime Fog"), 51: ("🌦️", "Light Drizzle"), 53: ("🌦️", "Drizzle"), 55: ("🌧️", "Heavy Drizzle"), 61: ("🌧️", "Light Rain"), 63: ("🌧️", "Rain"), 65: ("🌧️", "Heavy Rain"), 71: ("🌨️", "Light Snow"), 73: ("🌨️", "Snow"), 75: ("❄️", "Heavy Snow"), 80: ("🌦️", "Showers"), 81: ("🌧️", "Rain Showers"), 82: ("⛈️", "Heavy Showers"), 95: ("⛈️", "Thunderstorm")}
  loc_name, headers = "", {"User-Agent": "TourDePhilCycleTracker/1.0"}
  try:
    nr = requests.get(f"https://nominatim{dot}openstreetmap{dot}org/reverse?format=jsonv2&lat={lat}&lon={lon}&zoom=10", headers=headers, timeout=6)
    if nr.status_code == 200:
      addr = nr.json().get("address", {})
      town = addr.get("city") or addr.get("town") or addr.get("suburb") or addr.get("village") or addr.get("county") or ""
      region = addr.get("state") or addr.get("country") or ""
      loc_name = f"{town}, {region}" if (town and region) else (town or region)
  except Exception:
    pass
  if not loc_name:
    try:
      gr = requests.get(f"https://api{dot}bigdatacloud{dot}net/data/reverse-geocode-client?latitude={lat}&longitude={lon}&localityLanguage=en", headers=headers, timeout=6)
      if gr.status_code == 200:
        gd = gr.json()
        town, region = gd.get("city") or gd.get("locality") or "", gd.get("principalSubdivision") or gd.get("countryName") or ""
        loc_name = f"{town}, {region}" if (town and region) else (town or region)
    except Exception:
      pass
  try:
    r = requests.get(f"https://api{dot}open-meteo{dot}com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,wind_speed_10m,wind_direction_10m,weather_code&daily=weather_code,temperature_2m_max,temperature_2m_min,wind_speed_10m_max&timezone=auto&forecast_days=3", timeout=8)
    if r.status_code == 200:
      dw = r.json()
      cur = dw.get("current", {})
      icon, desc = wmo_icons.get(cur.get("weather_code", 0), ("🌡️", "Weather"))
      wdir = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"][round(cur.get("wind_direction_10m", 0) / 45) % 8]
      daily = dw.get("daily", {})
      times = daily.get("time", list())
      fc = [{"day": "Today" if i == 0 else datetime.fromisoformat(times[i]).strftime("%a"), "icon": wmo_icons.get(daily["weather_code"][i], ("🌡️", ""))[0], "max": round(daily["temperature_2m_max"][i]), "min": round(daily["temperature_2m_min"][i]), "wind": round(daily["wind_speed_10m_max"][i])} for i in range(min(3, len(times)))]
      return {"loc": loc_name, "temp": round(cur.get("temperature_2m", 0), 1), "wind": round(cur.get("wind_speed_10m", 0)), "dir": wdir, "icon": icon, "desc": desc, "forecast": fc}
  except Exception:
    pass
  return None

def main():
  auth = ("", PASSWORD) if PASSWORD else None
  xml_data = next((r.text for u in URLS if (r := requests.get(u, auth=auth, timeout=15)).status_code == 200 and "<kml" in r.text.lower()), None)
  root = ET.fromstring(xml_data)
  raw_points = list()
  for elem in root.iter():
    if elem.tag.endswith("Placemark"):
      ts = coords = evt = ""
      for child in elem.iter():
        if child.tag.endswith("when") and child.text:
          ts = child.text.strip()
        elif child.tag.endswith("Point"):
          for p in child:
            if p.tag.endswith("coordinates") and p.text:
              coords = p.text.strip()
        elif child.tag.endswith("Data") and child.attrib.get("name") == "Event":
          for v in child:
            if v.tag.endswith("value") and v.text:
              evt = v.text.strip()
      if coords:
        parts = coords.split(",")
        if len(parts) >= 2:
          raw_points.append({"time": ts, "lat": float(parts[1]), "lon": float(parts[0]), "ele": float(parts[2]) if len(parts) > 2 else 0.0, "event": evt})

  raw_points.sort(key=lambda p: p["time"])
  clean_points, seen = list(), set()
  for p in raw_points:
    if p["time"] in seen:
      if clean_points and "turned off" in p["event"].lower():
        clean_points[-1]["event"] = p["event"]
      continue
    if p["time"]:
      seen.add(p["time"])
    clean_points.append(p)

  cycle_segments, transits, stops = [list()], list(), list()
  cycle_km, in_car = 0.0, False
  mode_km = {"plane": 0.0, "boat": 0.0, "train": 0.0, "car": 0.0}
  elev_log = [{"km": 0.0, "ele": round(clean_points[0]["ele"], 1), "m": "bike"}]
  cycle_segments[0].append([clean_points[0]["lat"], clean_points[0]["lon"]])

  for i in range(1, len(clean_points)):
    prev, curr = clean_points[i - 1], clean_points[i]
    seg_km = haversine_km(prev["lat"], prev["lon"], curr["lat"], curr["lon"])
    hrs = (parse_iso(curr["time"]) - parse_iso(prev["time"])).total_seconds() / 3600.0 if (prev["time"] and curr["time"]) else 0.0
    speed = (seg_km / hrs) if hrs > 0 else 0.0
    override = check_override(prev["lat"], prev["lon"], curr["lat"], curr["lon"])
    over_water = is_open_water_crossing(prev["lat"], prev["lon"], curr["lat"], curr["lon"], seg_km, speed)
    is_train_leg = (not over_water) and (seg_km > 15.0 and speed > 115.0)
    is_car_leg = (not is_train_leg) and ((seg_km > 40.0) or (seg_km > 3.5 and speed > 36.0))
    if in_car and not is_train_leg and seg_km > 1.0 and speed > 18.0 and hrs <= 0.5:
      is_car_leg = True
    is_transit = bool(override) or (seg_km > 300.0) or (speed > 150.0) or over_water or is_train_leg or is_car_leg

    if not is_transit:
      in_car = False
      cycle_km += seg_km
      cycle_segments[-1].append([curr["lat"], curr["lon"]])
      elev_log.append({"km": round(cycle_km + sum(mode_km.values()), 2), "ele": round(curr["ele"], 1), "m": "bike"})
      if hrs >= MIN_STOP_HOURS and seg_km < 5.0:
        stops.append({"num": len(stops) + 1, "lat": prev["lat"], "lon": prev["lon"], "arr": prev["time"], "dep": curr["time"], "hrs": round(hrs, 1)})
    else:
      mode, emoji, label = override if override else classify_transit(seg_km, speed, over_water, is_train_leg)
      in_car = (mode == "car")
      mode_km[mode] += seg_km
      elev_log.append({"km": round(cycle_km + sum(mode_km.values()), 2), "ele": round(curr["ele"], 1), "m": mode})
      if transits and transits[-1]["mode"] == mode and transits[-1]["coords"][-1] == [prev["lat"], prev["lon"]]:
        transits[-1]["coords"].append([curr["lat"], curr["lon"]])
        transits[-1]["km"] = round(transits[-1]["km"] + seg_km, 1)
        transits[-1]["mid"] = transits[-1]["coords"][len(transits[-1]["coords"]) // 2]
      else:
        transits.append({"mode": mode, "emoji": emoji, "label": label, "km": round(seg_km, 1), "speed": round(speed, 1), "coords": [[prev["lat"], prev["lon"]], [curr["lat"], curr["lon"]]], "mid": [(prev["lat"] + curr["lat"]) / 2, (prev["lon"] + curr["lon"]) / 2]})
      cycle_segments.append([[curr["lat"], curr["lon"]]])

  latest = clean_points[-1]
  mins_since = (datetime.now(timezone.utc) - parse_iso(latest["time"])).total_seconds() / 60.0
  is_live = FORCE_LIVE_TEST or (("turned off" not in latest.get("event", "").lower()) and (mins_since <= ACTIVE_TIMEOUT_MINS))
  w = fetch_live_weather(latest["lat"], latest["lon"]) if is_live else None
  world_total_km = cycle_km + sum(mode_km.values())
  cutoff_km = max(0.0, world_total_km - 50.0)
  start_idx = next((max(0, idx - 1) for idx, pt in enumerate(elev_log) if pt["km"] >= cutoff_km), 0)
  elev_50 = [{"d": round(max(0.0, pt["km"] - cutoff_km), 1), "e": pt["ele"], "m": pt["m"]} for pt in elev_log[start_idx:]]
