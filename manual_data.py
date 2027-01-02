MANUAL_OVERRIDES = [
    {"p1": (-37.79, 144.95), "p2": (-38.14, 144.36), "rad": 15.0, "mode": "train", "emoji": "🚆", "label": "Train"},
    {"p1": (-34.926288, 138.595276), "p2": (-34.9450, 138.5306), "rad": 0.8, "mode": "car", "emoji": "🚗", "label": "Car"},
    {"p1": (13.6900, 100.7501), "p2": (13.7222, 100.7525), "rad": 0.8, "mode": "car", "emoji": "🚗", "label": "Car"},
    {"p1": (13.739446, 100.516775), "p2": (13.936650, 100.608259), "rad": 2.0, "mode": "train", "emoji": "🚆", "label": "Train"},
    {"p1": (13.936650, 100.608259), "p2": (14.376199, 100.587741), "rad": 2.0, "mode": "train", "emoji": "🚆", "label": "Train"},
    {"p1": (14.376199, 100.587741), "p2": (14.636068, 100.727160), "rad": 2.0, "mode": "train", "emoji": "🚆", "label": "Train"},
    {"p1": (14.636068, 100.727160), "p2": (15.467593, 100.173307), "rad": 2.0, "mode": "train", "emoji": "🚆", "label": "Train"},
    {"p1": (15.467593, 100.173307), "p2": (16.263306, 100.429856), "rad": 2.0, "mode": "train", "emoji": "🚆", "label": "Train"},
    {"p1": (16.263306, 100.429856), "p2": (16.818595, 100.264899), "rad": 2.0, "mode": "train", "emoji": "🚆", "label": "Train"},
    {"p1": (16.818595, 100.264899), "p2": (17.205697, 100.075331), "rad": 2.0, "mode": "train", "emoji": "🚆", "label": "Train"},
    {"p1": (17.205697, 100.075331), "p2": (17.747295, 100.127265), "rad": 2.0, "mode": "train", "emoji": "🚆", "label": "Train"},
    {"p1": (17.747295, 100.127265), "p2": (17.977358, 100.054506), "rad": 2.0, "mode": "train", "emoji": "🚆", "label": "Train"},
    {"p1": (17.977358, 100.054506), "p2": (18.127563, 99.846773), "rad": 2.0, "mode": "train", "emoji": "🚆", "label": "Train"},
    {"p1": (18.127563, 99.846773), "p2": (18.299832, 99.857096), "rad": 2.0, "mode": "train", "emoji": "🚆", "label": "Train"},
    {"p1": (18.299832, 99.857096), "p2": (18.193382, 99.534401), "rad": 2.0, "mode": "train", "emoji": "🚆", "label": "Train"},
    {"p1": (18.193382, 99.534401), "p2": (18.370985, 99.274784), "rad": 2.0, "mode": "train", "emoji": "🚆", "label": "Train"},
    {"p1": (18.370985, 99.274784), "p2": (18.521130, 99.257432), "rad": 2.0, "mode": "train", "emoji": "🚆", "label": "Train"},
    {"p1": (18.521130, 99.257432), "p2": (18.445016, 99.052355), "rad": 2.0, "mode": "train", "emoji": "🚆", "label": "Train"},
    {"p1": (18.445016, 99.052355), "p2": (18.783600, 99.016900), "rad": 2.0, "mode": "train", "emoji": "🚆", "label": "Train"},
    {"p1": (20.061131, 99.362883), "p2": (20.018613, 99.607178), "rad": 0.05, "mode": "boat", "emoji": "⛴️", "label": "Boat"},
]

# Sub-points helper for manual transit lines
MEL_GEELONG_VIA = [
    [-37.800384, 144.931516],
    [-37.802538, 144.895909],
    [-37.796769, 144.845517],
    [-37.784960, 144.824699],
    [-37.772858, 144.746202],
    [-37.829479, 144.716695],
    [-37.826370, 144.647659],
    [-37.853509, 144.607591],
    [-37.923277, 144.593718],
    [-37.970779, 144.482156],
    [-38.034663, 144.401865],
    [-38.100553, 144.363188],
]

WARRNAMBOOL_PF_VIA = [
    [-38.358162, 142.441821],
    [-38.327896, 142.398711],
    [-38.338901, 142.322455],
    [-38.349193, 142.270958],
]

NAMPHE_VIENGPHOUKHA_VIA = [
    [20.548101, 100.978575],
    [20.549362, 100.985724],
    [20.547493, 100.989020],
    [20.555187, 100.994729],
    [20.554274, 101.002111],
    [20.557577, 101.006986],
    [20.554924, 101.012557],
    [20.556949, 101.017318],
    [20.560271, 101.019010],
    [20.562394, 101.023048],    
    [20.568920, 101.027880],
    [20.577452, 101.028948],
    [20.583186, 101.035092],
    [20.580871, 101.039646],
    [20.578078, 101.037672],
    [20.575216, 101.042275],
    [20.579344, 101.047510],
    [20.586222, 101.049076],
    [20.592067, 101.059140],
    [20.605707, 101.065737],
    [20.618047, 101.074417],
    [20.629520, 101.083793],
    [20.640457, 101.081369],
    [20.651828, 101.073737],
    [20.657245, 101.060085],
]

MANUAL_POINTS = [
    # 0. Trip Start at Wellington Airport (04:00 NZDT Nov 22 = 15:00 UTC Nov 21)
    {"time": "2026-11-21T15:00:00Z", "lat": -41.3268, "lon": 174.8069, "ele": 13.0, "text": "", "event": "Trip Start - Wellington Airport"},
    
    # 1. Left Adelaide accommodation (06:10 ACDT = 19:40 UTC Dec 14)
    {"time": "2026-12-14T19:40:00Z", "lat": -34.926288, "lon": 138.595276, "ele": 40.0, "text": "", "event": "Manual Point"},
    
    # 2. Arrived Adelaide Airport (06:30 ACDT = 20:00 UTC Dec 14) & Departed 4h later (10:30 ACDT = 00:00 UTC Dec 15)
    {"time": "2026-12-14T20:00:00Z", "lat": -34.9450, "lon": 138.5306, "ele": 6.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-15T00:00:00Z", "lat": -34.9450, "lon": 138.5306, "ele": 6.0, "text": "", "event": "Manual Point"},
    
    # 3. Layover at Kuala Lumpur International Airport (17:30 MYT = 09:30 UTC Dec 15, depart 12:30 UTC)
    {"time": "2026-12-15T09:30:00Z", "lat": 2.7456, "lon": 101.7099, "ele": 21.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-15T12:30:00Z", "lat": 2.7456, "lon": 101.7099, "ele": 21.0, "text": "", "event": "Manual Point"},
    
    # 4. Arrived Suvarnabhumi Airport Bangkok (21:30 ICT = 14:30 UTC Dec 15)
    {"time": "2026-12-15T14:30:00Z", "lat": 13.6900, "lon": 100.7501, "ele": 2.0, "text": "", "event": "Manual Point"},
    
    # 5. Arrived Grand BS Airport Hotel Suvarnabhumi via taxi (22:30 ICT = 15:30 UTC Dec 15)
    {"time": "2026-12-15T15:30:00Z", "lat": 13.7222, "lon": 100.7525, "ele": 3.0, "text": "", "event": "Manual Point"},
    
    # 6. Departed Jomtien via taxi (08:00 ICT = 01:00 UTC Dec 21)
    {"time": "2026-12-21T01:00:00Z", "lat": 12.891722, "lon": 100.883833, "ele": 5.0, "text": "", "event": "Manual Point"},
    # 6a. Sub-point 1 (08:06 ICT = 01:06:40 UTC Dec 21)
    {"time": "2026-12-21T01:06:40Z", "lat": 12.945354, "lon": 100.904629, "ele": 15.0, "text": "", "event": "Manual Point"},
    # 6b. Sub-point 2 (08:11 ICT = 01:11:04 UTC Dec 21)
    {"time": "2026-12-21T01:11:04Z", "lat": 12.949729, "lon": 100.936595, "ele": 22.5, "text": "", "event": "Manual Point"},
    # 6c. Sub-point 3 (08:13 ICT = 01:13:16 UTC Dec 21)
    {"time": "2026-12-21T01:13:16Z", "lat": 12.952209, "lon": 100.967990, "ele": 26.3, "text": "", "event": "Manual Point"},
    # 6d. Sub-point 4 (08:15 ICT = 01:15:29 UTC Dec 21)
    {"time": "2026-12-21T01:15:29Z", "lat": 12.965752, "lon": 100.979663, "ele": 30.0, "text": "", "event": "Manual Point"},
    # 6e. Sub-point 5 (08:21 ICT = 01:21:34 UTC Dec 21)
    {"time": "2026-12-21T01:21:34Z", "lat": 13.010550, "lon": 100.996010, "ele": 31.7, "text": "", "event": "Manual Point"},
    # 6f. Sub-point 6 (08:27 ICT = 01:27:40 UTC Dec 21)
    {"time": "2026-12-21T01:27:40Z", "lat": 13.071236, "lon": 100.994345, "ele": 33.4, "text": "", "event": "Manual Point"},
    # 6g. Sub-point 7 (08:33 ICT = 01:33:16 UTC Dec 21)
    {"time": "2026-12-21T01:33:16Z", "lat": 13.118858, "lon": 100.984000, "ele": 35.0, "text": "", "event": "Manual Point"},
    # 6h. Sub-point 8 (08:37 ICT = 01:37:12 UTC Dec 21)
    {"time": "2026-12-21T01:37:12Z", "lat": 13.152776, "lon": 100.985671, "ele": 32.2, "text": "", "event": "Manual Point"},
    # 6i. Sub-point 9 (08:44 ICT = 01:44:31 UTC Dec 21)
    {"time": "2026-12-21T01:44:31Z", "lat": 13.215741, "lon": 101.005888, "ele": 27.0, "text": "", "event": "Manual Point"},
    # 6j. Sub-point 10 (08:49 ICT = 01:49:44 UTC Dec 21)
    {"time": "2026-12-21T01:49:44Z", "lat": 13.260708, "lon": 100.989719, "ele": 23.3, "text": "", "event": "Manual Point"},
    # 6k. Sub-point 11 (08:54 ICT = 01:54:27 UTC Dec 21)
    {"time": "2026-12-21T01:54:27Z", "lat": 13.300834, "lon": 100.996624, "ele": 20.0, "text": "", "event": "Manual Point"},
    # 6l. Sub-point 12 (09:00 ICT = 02:00:05 UTC Dec 21)
    {"time": "2026-12-21T02:00:05Z", "lat": 13.347802, "lon": 101.030132, "ele": 17.6, "text": "", "event": "Manual Point"},
    # 6m. Sub-point 13 (09:06 ICT = 02:06:06 UTC Dec 21)
    {"time": "2026-12-21T02:06:06Z", "lat": 13.398636, "lon": 101.047166, "ele": 15.0, "text": "", "event": "Manual Point"},
    # 6n. Sub-point 14 (09:17 ICT = 02:17:47 UTC Dec 21)
    {"time": "2026-12-21T02:17:47Z", "lat": 13.495732, "lon": 101.046996, "ele": 10.0, "text": "", "event": "Manual Point"},
    # 6o. Sub-point 15 (09:32 ICT = 02:32:47 UTC Dec 21)
    {"time": "2026-12-21T02:32:47Z", "lat": 13.595013, "lon": 100.962036, "ele": 6.0, "text": "", "event": "Manual Point"},
    # 6p. Sub-point 16 (09:49 ICT = 02:49:44 UTC Dec 21)
    {"time": "2026-12-21T02:49:44Z", "lat": 13.675484, "lon": 100.836697, "ele": 4.0, "text": "", "event": "Manual Point"},
    # 6q. Sub-point 17 (09:57 ICT = 02:57:22 UTC Dec 21)
    {"time": "2026-12-21T02:57:22Z", "lat": 13.733913, "lon": 100.805716, "ele": 4.0, "text": "", "event": "Manual Point"},
    # 6r. Sub-point 18 (10:05 ICT = 03:05:25 UTC Dec 21)
    {"time": "2026-12-21T03:05:25Z", "lat": 13.729782, "lon": 100.734289, "ele": 4.4, "text": "", "event": "Manual Point"},
    # 6s. Sub-point 19 (10:22 ICT = 03:22:45 UTC Dec 21)
    {"time": "2026-12-21T03:22:45Z", "lat": 13.742973, "lon": 100.613085, "ele": 5.0, "text": "", "event": "Manual Point"},
    # 6t. Sub-point 20 (10:24 ICT = 03:24:35 UTC Dec 21)
    {"time": "2026-12-21T03:24:35Z", "lat": 13.754843, "lon": 100.580762, "ele": 4.7, "text": "", "event": "Manual Point"},
    # 6u. Sub-point 21 (10:26 ICT = 03:26:25 UTC Dec 21)
    {"time": "2026-12-21T03:26:25Z", "lat": 13.757744, "lon": 100.548776, "ele": 4.4, "text": "", "event": "Manual Point"},
    # 6v. Sub-point 22 (10:28 ICT = 03:28:15 UTC Dec 21)
    {"time": "2026-12-21T03:28:15Z", "lat": 13.756337, "lon": 100.523437, "ele": 4.1, "text": "", "event": "Manual Point"},
    
    # 7. Arrived Bangkok Train Station (Hua Lamphong) (10:30 ICT = 03:30 UTC Dec 21)
    {"time": "2026-12-21T03:30:00Z", "lat": 13.739446, "lon": 100.516775, "ele": 4.0, "text": "", "event": "Manual Point"},
    
    # 8. Departed Bangkok Train Station (Hua Lamphong) on train (14:30 ICT = 07:30 UTC Dec 21)
    {"time": "2026-12-21T07:30:00Z", "lat": 13.739446, "lon": 100.516775, "ele": 4.0, "text": "", "event": "Manual Point"},
    # 8.1 Train sub-point 1 (14:56 ICT = 07:56:29 UTC Dec 21)
    {"time": "2026-12-21T07:56:29Z", "lat": 13.936650, "lon": 100.608259, "ele": 6.0, "text": "", "event": "Manual Point"},
    # 8.2 Train sub-point 2 (15:25 ICT = 08:25:47 UTC Dec 21)
    {"time": "2026-12-21T08:25:47Z", "lat": 14.173925, "lon": 100.576992, "ele": 7.1, "text": "", "event": "Manual Point"},
    # 8.3 Train sub-point 3 (15:38 ICT = 08:38:31 UTC Dec 21)
    {"time": "2026-12-21T08:38:31Z", "lat": 14.277414, "lon": 100.589073, "ele": 7.5, "text": "", "event": "Manual Point"},
    # 8.4 Train sub-point 4 (15:45 ICT = 08:45:26 UTC Dec 21)
    {"time": "2026-12-21T08:45:26Z", "lat": 14.333660, "lon": 100.582448, "ele": 7.8, "text": "", "event": "Manual Point"},
    # 8.5 Train sub-point 5 (15:50 ICT = 08:50:41 UTC Dec 21)
    {"time": "2026-12-21T08:50:41Z", "lat": 14.376199, "lon": 100.587741, "ele": 8.0, "text": "", "event": "Manual Point"},
    # 8.6 Train sub-point 6 (16:10 ICT = 09:10:02 UTC Dec 21)
    {"time": "2026-12-21T09:10:02Z", "lat": 14.456197, "lon": 100.728380, "ele": 11.4, "text": "", "event": "Manual Point"},
    # 8.7 Train sub-point 7 (16:32 ICT = 09:32:02 UTC Dec 21)
    {"time": "2026-12-21T09:32:02Z", "lat": 14.636068, "lon": 100.727160, "ele": 15.0, "text": "", "event": "Manual Point"},
    # 8.8 Train sub-point 8 (16:39 ICT = 09:39:59 UTC Dec 21)
    {"time": "2026-12-21T09:39:59Z", "lat": 14.695974, "lon": 100.700881, "ele": 15.6, "text": "", "event": "Manual Point"},
    # 8.9 Train sub-point 9 (16:55 ICT = 09:55:11 UTC Dec 21)
    {"time": "2026-12-21T09:55:11Z", "lat": 14.790109, "lon": 100.617271, "ele": 16.9, "text": "", "event": "Manual Point"},
    # 8.10 Train sub-point 10 (17:22 ICT = 10:22:41 UTC Dec 21)
    {"time": "2026-12-21T10:22:41Z", "lat": 15.009908, "lon": 100.568962, "ele": 19.2, "text": "", "event": "Manual Point"},
    # 8.11 Train sub-point 11 (17:58 ICT = 10:58:28 UTC Dec 21)
    {"time": "2026-12-21T10:58:28Z", "lat": 15.225000, "lon": 100.362445, "ele": 22.1, "text": "", "event": "Manual Point"},
    # 8.12 Train sub-point 12 (18:14 ICT = 11:14:25 UTC Dec 21)
    {"time": "2026-12-21T11:14:25Z", "lat": 15.346504, "lon": 100.315427, "ele": 23.4, "text": "", "event": "Manual Point"},
    # 8.13 Train sub-point 13 (18:36 ICT = 11:36:50 UTC Dec 21)
    {"time": "2026-12-21T11:36:50Z", "lat": 15.467593, "lon": 100.173307, "ele": 25.0, "text": "", "event": "Manual Point"},
    # 8.14 Train sub-point 14 (18:51 ICT = 11:51:38 UTC Dec 21)
    {"time": "2026-12-21T11:51:38Z", "lat": 15.588293, "lon": 100.176787, "ele": 26.7, "text": "", "event": "Manual Point"},
    # 8.15 Train sub-point 15 (19:05 ICT = 12:05:31 UTC Dec 21)
    {"time": "2026-12-21T12:05:31Z", "lat": 15.698756, "lon": 100.150143, "ele": 28.4, "text": "", "event": "Manual Point"},
    # 8.16 Train sub-point 16 (19:12 ICT = 12:12:44 UTC Dec 21)
    {"time": "2026-12-21T12:12:44Z", "lat": 15.724192, "lon": 100.205421, "ele": 29.2, "text": "", "event": "Manual Point"},
    # 8.17 Train sub-point 17 (19:18 ICT = 12:18:17 UTC Dec 21)
    {"time": "2026-12-21T12:18:17Z", "lat": 15.739137, "lon": 100.249875, "ele": 29.9, "text": "", "event": "Manual Point"},
    # 8.18 Train sub-point 18 (19:50 ICT = 12:50:39 UTC Dec 21)
    {"time": "2026-12-21T12:50:39Z", "lat": 15.983798, "lon": 100.351276, "ele": 33.7, "text": "", "event": "Manual Point"},
    # 8.19 Train sub-point 19 (20:05 ICT = 13:05:35 UTC Dec 21)
    {"time": "2026-12-21T13:05:35Z", "lat": 16.090479, "lon": 100.409451, "ele": 35.4, "text": "", "event": "Manual Point"},
    # 8.20 Train sub-point 20 (20:26 ICT = 13:26:52 UTC Dec 21)
    {"time": "2026-12-21T13:26:52Z", "lat": 16.263306, "lon": 100.429856, "ele": 38.0, "text": "", "event": "Manual Point"},
    # 8.21 Train sub-point 21 (21:00 ICT = 14:00:26 UTC Dec 21)
    {"time": "2026-12-21T14:00:26Z", "lat": 16.518808, "lon": 100.328205, "ele": 41.3, "text": "", "event": "Manual Point"},
    # 8.22 Train sub-point 22 (21:13 ICT = 14:13:17 UTC Dec 21)
    {"time": "2026-12-21T14:13:17Z", "lat": 16.614357, "lon": 100.282513, "ele": 42.6, "text": "", "event": "Manual Point"},
    # 8.23 Train sub-point 23 (21:26 ICT = 14:26:21 UTC Dec 21)
    {"time": "2026-12-21T14:26:21Z", "lat": 16.719177, "lon": 100.263392, "ele": 43.9, "text": "", "event": "Manual Point"},
    # 8.24 Train sub-point 24 (21:38 ICT = 14:38:30 UTC Dec 21)
    {"time": "2026-12-21T14:38:30Z", "lat": 16.818595, "lon": 100.264899, "ele": 45.0, "text": "", "event": "Manual Point"},
    # 8.25 Train sub-point 25 (21:44 ICT = 14:44:37 UTC Dec 21)
    {"time": "2026-12-21T14:44:37Z", "lat": 16.868595, "lon": 100.266664, "ele": 46.5, "text": "", "event": "Manual Point"},
    # 8.26 Train sub-point 26 (22:12 ICT = 15:12:51 UTC Dec 21)
    {"time": "2026-12-21T15:12:51Z", "lat": 17.082599, "lon": 100.176773, "ele": 53.5, "text": "", "event": "Manual Point"},
    # 8.27 Train sub-point 27 (22:36 ICT = 15:36:49 UTC Dec 21)
    {"time": "2026-12-21T15:36:49Z", "lat": 17.205697, "lon": 100.075331, "ele": 58.0, "text": "", "event": "Manual Point"},
    # 8.28 Train sub-point 28 (22:43 ICT = 15:43:51 UTC Dec 21)
    {"time": "2026-12-21T15:43:51Z", "lat": 17.260684, "lon": 100.092375, "ele": 61.9, "text": "", "event": "Manual Point"},
    # 8.29 Train sub-point 29 (22:57 ICT = 15:57:18 UTC Dec 21)
    {"time": "2026-12-21T15:57:18Z", "lat": 17.369116, "lon": 100.075125, "ele": 69.3, "text": "", "event": "Manual Point"},
    # 8.30 Train sub-point 30 (23:03 ICT = 16:03:21 UTC Dec 21)
    {"time": "2026-12-21T16:03:21Z", "lat": 17.413251, "lon": 100.098103, "ele": 72.7, "text": "", "event": "Manual Point"},
    # 8.31 Train sub-point 31 (23:11 ICT = 16:11:25 UTC Dec 21)
    {"time": "2026-12-21T16:11:25Z", "lat": 17.478256, "lon": 100.109425, "ele": 77.1, "text": "", "event": "Manual Point"},
    # 8.32 Train sub-point 32 (23:18 ICT = 16:18:45 UTC Dec 21)
    {"time": "2026-12-21T16:18:45Z", "lat": 17.538053, "lon": 100.099728, "ele": 81.2, "text": "", "event": "Manual Point"},
    # 8.33 Train sub-point 33 (23:30 ICT = 16:30:42 UTC Dec 21)
    {"time": "2026-12-21T16:30:42Z", "lat": 17.635685, "lon": 100.099230, "ele": 87.8, "text": "", "event": "Manual Point"},
    # 8.34 Train sub-point 34 (23:33 ICT = 16:33:39 UTC Dec 21)
    {"time": "2026-12-21T16:33:39Z", "lat": 17.648021, "lon": 100.120931, "ele": 89.4, "text": "", "event": "Manual Point"},
    # 8.35 Train sub-point 35 (23:45 ICT = 16:45:48 UTC Dec 21)
    {"time": "2026-12-21T16:45:48Z", "lat": 17.747295, "lon": 100.127265, "ele": 95.0, "text": "", "event": "Manual Point"},
    # 8.36 Train sub-point 36 (23:49 ICT = 16:49:44 UTC Dec 21)
    {"time": "2026-12-21T16:49:44Z", "lat": 17.772931, "lon": 100.107192, "ele": 104.2, "text": "", "event": "Manual Point"},
    # 8.37 Train sub-point 37 (23:57 ICT = 16:57:10 UTC Dec 21)
    {"time": "2026-12-21T16:57:10Z", "lat": 17.817766, "lon": 100.063994, "ele": 121.6, "text": "", "event": "Manual Point"},
    # 8.38 Train sub-point 38 (23:59 ICT = 16:59:59 UTC Dec 21)
    {"time": "2026-12-21T16:59:59Z", "lat": 17.831344, "lon": 100.044291, "ele": 128.2, "text": "", "event": "Manual Point"},
    # 8.39 Train sub-point 39 (00:03 ICT = 17:03:20 UTC Dec 21)
    {"time": "2026-12-21T17:03:20Z", "lat": 17.858722, "lon": 100.044983, "ele": 136.0, "text": "", "event": "Manual Point"},
    # 8.40 Train sub-point 40 (00:05 ICT = 17:05:23 UTC Dec 21)
    {"time": "2026-12-21T17:05:23Z", "lat": 17.874149, "lon": 100.038130, "ele": 140.8, "text": "", "event": "Manual Point"},
    # 8.41 Train sub-point 41 (00:10 ICT = 17:10:20 UTC Dec 21)
    {"time": "2026-12-21T17:10:20Z", "lat": 17.907782, "lon": 100.062358, "ele": 152.4, "text": "", "event": "Manual Point"},
    # 8.42 Train sub-point 42 (00:12 ICT = 17:12:34 UTC Dec 21)
    {"time": "2026-12-21T17:12:34Z", "lat": 17.925858, "lon": 100.059380, "ele": 157.7, "text": "", "event": "Manual Point"},
    # 8.43 Train sub-point 43 (00:14 ICT = 17:14:46 UTC Dec 21)
    {"time": "2026-12-21T17:14:46Z", "lat": 17.943247, "lon": 100.054602, "ele": 162.8, "text": "", "event": "Manual Point"},
    # 8.44 Train sub-point 44 (00:16 ICT = 17:16:26 UTC Dec 21)
    {"time": "2026-12-21T17:16:26Z", "lat": 17.956517, "lon": 100.058450, "ele": 163.9, "text": "", "event": "Manual Point"},
    # 8.45 Train sub-point 45 (00:19 ICT = 17:19:00 UTC Dec 21)
    {"time": "2026-12-21T17:19:00Z", "lat": 17.977358, "lon": 100.054506, "ele": 165.0, "text": "", "event": "Manual Point"},
    # 8.46 Train sub-point 46 (00:28 ICT = 17:28:53 UTC Dec 21)
    {"time": "2026-12-21T17:28:53Z", "lat": 17.999541, "lon": 99.983289, "ele": 178.9, "text": "", "event": "Manual Point"},
    # 8.47 Train sub-point 47 (00:32 ICT = 17:32:56 UTC Dec 21)
    {"time": "2026-12-21T17:32:56Z", "lat": 18.015536, "lon": 99.952427, "ele": 184.6, "text": "", "event": "Manual Point"},
    # 8.48 Train sub-point 48 (00:35 ICT = 17:35:25 UTC Dec 21)
    {"time": "2026-12-21T17:35:25Z", "lat": 18.033008, "lon": 99.941269, "ele": 188.0, "text": "", "event": "Manual Point"},
    # 8.49 Train sub-point 49 (00:37 ICT = 17:37:46 UTC Dec 21)
    {"time": "2026-12-21T17:37:46Z", "lat": 18.036279, "lon": 99.921118, "ele": 191.3, "text": "", "event": "Manual Point"},
    # 8.50 Train sub-point 50 (00:40 ICT = 17:40:38 UTC Dec 21)
    {"time": "2026-12-21T17:40:38Z", "lat": 18.059468, "lon": 99.918436, "ele": 195.4, "text": "", "event": "Manual Point"},
    # 8.51 Train sub-point 51 (00:43 ICT = 17:43:57 UTC Dec 21)
    {"time": "2026-12-21T17:43:57Z", "lat": 18.086477, "lon": 99.922675, "ele": 200.0, "text": "", "event": "Manual Point"},
    # 8.52 Train sub-point 52 (00:53 ICT = 17:53:27 UTC Dec 21)
    {"time": "2026-12-21T17:53:27Z", "lat": 18.122353, "lon": 99.850463, "ele": 209.6, "text": "", "event": "Manual Point"},
    # 8.53 Train sub-point 53 (00:54 ICT = 17:54:13 UTC Dec 21)
    {"time": "2026-12-21T17:54:13Z", "lat": 18.127563, "lon": 99.846773, "ele": 210.0, "text": "", "event": "Manual Point"},
    # 8.54 Train sub-point 54 (00:57 ICT = 17:57:05 UTC Dec 21)
    {"time": "2026-12-21T17:57:05Z", "lat": 18.148106, "lon": 99.859011, "ele": 217.0, "text": "", "event": "Manual Point"},
    # 8.55 Train sub-point 55 (00:59 ICT = 17:59:24 UTC Dec 21)
    {"time": "2026-12-21T17:59:24Z", "lat": 18.164821, "lon": 99.869309, "ele": 222.5, "text": "", "event": "Manual Point"},
    # 8.56 Train sub-point 56 (01:04 ICT = 18:04:52 UTC Dec 21)
    {"time": "2026-12-21T18:04:52Z", "lat": 18.209515, "lon": 99.869715, "ele": 235.6, "text": "", "event": "Manual Point"},
    # 8.57 Train sub-point 57 (01:06 ICT = 18:06:24 UTC Dec 21)
    {"time": "2026-12-21T18:06:24Z", "lat": 18.219318, "lon": 99.877867, "ele": 239.2, "text": "", "event": "Manual Point"},
    # 8.58 Train sub-point 58 (01:09 ICT = 18:09:42 UTC Dec 21)
    {"time": "2026-12-21T18:09:42Z", "lat": 18.246069, "lon": 99.875507, "ele": 247.1, "text": "", "event": "Manual Point"},
    # 8.59 Train sub-point 59 (01:11 ICT = 18:11:53 UTC Dec 21)
    {"time": "2026-12-21T18:11:53Z", "lat": 18.263518, "lon": 99.879366, "ele": 252.3, "text": "", "event": "Manual Point"},
    # 8.60 Train sub-point 60 (01:13 ICT = 18:13:03 UTC Dec 21)
    {"time": "2026-12-21T18:13:03Z", "lat": 18.268309, "lon": 99.870720, "ele": 255.1, "text": "", "event": "Manual Point"},
    # 8.61 Train sub-point 61 (01:14 ICT = 18:14:37 UTC Dec 21)
    {"time": "2026-12-21T18:14:37Z", "lat": 18.278967, "lon": 99.863284, "ele": 258.8, "text": "", "event": "Manual Point"},
    # 8.62 Train sub-point 62 (01:16 ICT = 18:16:09 UTC Dec 21)
    {"time": "2026-12-21T18:16:09Z", "lat": 18.290505, "lon": 99.867145, "ele": 262.4, "text": "", "event": "Manual Point"},
    # 8.63 Train sub-point 63 (01:17 ICT = 18:17:44 UTC Dec 21)
    {"time": "2026-12-21T18:17:44Z", "lat": 18.299832, "lon": 99.857096, "ele": 265.0, "text": "", "event": "Manual Point"},
    # 8.64 Train sub-point 64 (01:19 ICT = 18:19:40 UTC Dec 21)
    {"time": "2026-12-21T18:19:40Z", "lat": 18.303332, "lon": 99.840910, "ele": 264.0, "text": "", "event": "Manual Point"},
    # 8.65 Train sub-point 65 (01:21 ICT = 18:21:48 UTC Dec 21)
    {"time": "2026-12-21T18:21:48Z", "lat": 18.296814, "lon": 99.824039, "ele": 262.9, "text": "", "event": "Manual Point"},
    # 8.66 Train sub-point 66 (01:24 ICT = 18:24:53 UTC Dec 21)
    {"time": "2026-12-21T18:24:53Z", "lat": 18.277539, "lon": 99.806744, "ele": 261.3, "text": "", "event": "Manual Point"},
    # 8.67 Train sub-point 67 (01:29 ICT = 18:29:53 UTC Dec 21)
    {"time": "2026-12-21T18:29:53Z", "lat": 18.267088, "lon": 99.765428, "ele": 258.7, "text": "", "event": "Manual Point"},
    # 8.68 Train sub-point 68 (01:35 ICT = 18:35:30 UTC Dec 21)
    {"time": "2026-12-21T18:35:30Z", "lat": 18.266076, "lon": 99.717013, "ele": 255.7, "text": "", "event": "Manual Point"},
    # 8.69 Train sub-point 69 (01:38 ICT = 18:38:01 UTC Dec 21)
    {"time": "2026-12-21T18:38:01Z", "lat": 18.253980, "lon": 99.700166, "ele": 254.4, "text": "", "event": "Manual Point"},
    # 8.70 Train sub-point 70 (01:38 ICT = 18:38:48 UTC Dec 21)
    {"time": "2026-12-21T18:38:48Z", "lat": 18.253074, "lon": 99.693439, "ele": 254.0, "text": "", "event": "Manual Point"},
    # 8.71 Train sub-point 71 (01:41 ICT = 18:41:20 UTC Dec 21)
    {"time": "2026-12-21T18:41:20Z", "lat": 18.253584, "lon": 99.671649, "ele": 252.6, "text": "", "event": "Manual Point"},
    # 8.72 Train sub-point 72 (01:50 ICT = 18:50:47 UTC Dec 21)
    {"time": "2026-12-21T18:50:47Z", "lat": 18.235243, "lon": 99.594022, "ele": 247.7, "text": "", "event": "Manual Point"},
    # 8.73 Train sub-point 73 (01:59 ICT = 18:59:26 UTC Dec 21)
    {"time": "2026-12-21T18:59:26Z", "lat": 18.193382, "lon": 99.534401, "ele": 240.0, "text": "", "event": "Manual Point"},
    # 8.74 Train sub-point 74 (02:11 ICT = 19:11:51 UTC Dec 21)
    {"time": "2026-12-21T19:11:51Z", "lat": 18.277969, "lon": 99.475762, "ele": 291.7, "text": "", "event": "Manual Point"},
    # 8.75 Train sub-point 75 (02:27 ICT = 19:27:55 UTC Dec 21)
    {"time": "2026-12-21T19:27:55Z", "lat": 18.344095, "lon": 99.356113, "ele": 367.2, "text": "", "event": "Manual Point"},
    # 8.76 Train sub-point 76 (02:31 ICT = 19:31:53 UTC Dec 21)
    {"time": "2026-12-21T19:31:53Z", "lat": 18.367499, "lon": 99.332349, "ele": 385.5, "text": "", "event": "Manual Point"},
    # 8.77 Train sub-point 77 (02:35 ICT = 19:35:04 UTC Dec 21)
    {"time": "2026-12-21T19:35:04Z", "lat": 18.379610, "lon": 99.308007, "ele": 400.2, "text": "", "event": "Manual Point"},
    # 8.78 Train sub-point 78 (02:38 ICT = 19:38:08 UTC Dec 21)
    {"time": "2026-12-21T19:38:08Z", "lat": 18.364965, "lon": 99.287142, "ele": 406.5, "text": "", "event": "Manual Point"},
    # 8.79 Train sub-point 79 (02:39 ICT = 19:39:42 UTC Dec 21)
    {"time": "2026-12-21T19:39:42Z", "lat": 18.370985, "lon": 99.274784, "ele": 410.0, "text": "", "event": "Manual Point"},
    # 8.80 Train sub-point 80 (02:44 ICT = 19:44:12 UTC Dec 21)
    {"time": "2026-12-21T19:44:12Z", "lat": 18.405090, "lon": 99.261940, "ele": 448.6, "text": "", "event": "Manual Point"},
    # 8.81 Train sub-point 81 (02:47 ICT = 19:47:20 UTC Dec 21)
    {"time": "2026-12-21T19:47:20Z", "lat": 18.430254, "lon": 99.267184, "ele": 475.5, "text": "", "event": "Manual Point"},
    # 8.82 Train sub-point 82 (02:52 ICT = 19:52:29 UTC Dec 21)
    {"time": "2026-12-21T19:52:29Z", "lat": 18.472226, "lon": 99.264499, "ele": 519.6, "text": "", "event": "Manual Point"},
    # 8.83 Train sub-point 83 (02:56 ICT = 19:56:29 UTC Dec 21)
    {"time": "2026-12-21T19:56:29Z", "lat": 18.504863, "lon": 99.265688, "ele": 554.0, "text": "", "event": "Manual Point"},
    # 8.84 Train sub-point 84 (02:58 ICT = 19:58:44 UTC Dec 21)
    {"time": "2026-12-21T19:58:44Z", "lat": 18.521130, "lon": 99.257432, "ele": 575.0, "text": "", "event": "Manual Point"},
    # 8.85 Train sub-point 85 (03:00 ICT = 20:00:39 UTC Dec 21)
    {"time": "2026-12-21T20:00:39Z", "lat": 18.513200, "lon": 99.242205, "ele": 558.2, "text": "", "event": "Manual Point"},
    # 8.86 Train sub-point 86 (03:02 ICT = 20:02:50 UTC Dec 21)
    {"time": "2026-12-21T20:02:50Z", "lat": 18.513444, "lon": 99.223411, "ele": 539.1, "text": "", "event": "Manual Point"},
    # 8.87 Train sub-point 87 (03:04 ICT = 20:04:49 UTC Dec 21)
    {"time": "2026-12-21T20:04:49Z", "lat": 18.508305, "lon": 99.206961, "ele": 521.6, "text": "", "event": "Manual Point"},
    # 8.88 Train sub-point 88 (03:09 ICT = 20:09:37 UTC Dec 21)
    {"time": "2026-12-21T20:09:37Z", "lat": 18.479764, "lon": 99.178998, "ele": 479.4, "text": "", "event": "Manual Point"},
    # 8.89 Train sub-point 89 (03:16 ICT = 20:16:07 UTC Dec 21)
    {"time": "2026-12-21T20:16:07Z", "lat": 18.456681, "lon": 99.128203, "ele": 422.4, "text": "", "event": "Manual Point"},
    # 8.90 Train sub-point 90 (03:21 ICT = 20:21:02 UTC Dec 21)
    {"time": "2026-12-21T20:21:02Z", "lat": 18.455433, "lon": 99.085909, "ele": 379.2, "text": "", "event": "Manual Point"},
    # 8.91 Train sub-point 91 (03:23 ICT = 20:23:10 UTC Dec 21)
    {"time": "2026-12-21T20:23:10Z", "lat": 18.445016, "lon": 99.052355, "ele": 295.0, "text": "", "event": "Manual Point"},
    # 8.92 Train sub-point 92 (03:25 ICT = 20:25:05 UTC Dec 21)
    {"time": "2026-12-21T20:25:05Z", "lat": 18.476898, "lon": 99.059108, "ele": 343.7, "text": "", "event": "Manual Point"},
    # 8.93 Train sub-point 93 (03:28 ICT = 20:28:06 UTC Dec 21)
    {"time": "2026-12-21T20:28:06Z", "lat": 18.501428, "lon": 99.059388, "ele": 317.4, "text": "", "event": "Manual Point"},
    # 8.94 Train sub-point 94 (03:30 ICT = 20:30:13 UTC Dec 21)
    {"time": "2026-12-21T20:30:13Z", "lat": 18.517319, "lon": 99.052147, "ele": 298.7, "text": "", "event": "Manual Point"},
    # 8.95 Train sub-point 95 (03:31 ICT = 20:31:59 UTC Dec 21)
    {"time": "2026-12-21T20:31:59Z", "lat": 18.532111, "lon": 99.051593, "ele": 295.3, "text": "", "event": "Manual Point"},
    # 8.96 Train sub-point 96 (03:35 ICT = 20:35:04 UTC Dec 21)
    {"time": "2026-12-21T20:35:04Z", "lat": 18.556415, "lon": 99.045046, "ele": 296.5, "text": "", "event": "Manual Point"},
    # 8.97 Train sub-point 97 (03:39 ICT = 20:39:05 UTC Dec 21)
    {"time": "2026-12-21T20:39:05Z", "lat": 18.581231, "lon": 99.022165, "ele": 298.1, "text": "", "event": "Manual Point"},
    # 8.98 Train sub-point 98 (03:41 ICT = 20:41:17 UTC Dec 21)
    {"time": "2026-12-21T20:41:17Z", "lat": 18.599419, "lon": 99.021271, "ele": 298.9, "text": "", "event": "Manual Point"},
    # 8.99 Train sub-point 99 (03:45 ICT = 20:45:43 UTC Dec 21)
    {"time": "2026-12-21T20:45:43Z", "lat": 18.630502, "lon": 99.040317, "ele": 300.7, "text": "", "event": "Manual Point"},
    # 8.100 Train sub-point 100 (03:47 ICT = 20:47:59 UTC Dec 21)
    {"time": "2026-12-21T20:47:59Z", "lat": 18.648659, "lon": 99.044586, "ele": 301.5, "text": "", "event": "Manual Point"},
    # 8.101 Train sub-point 101 (03:54 ICT = 20:54:24 UTC Dec 21)
    {"time": "2026-12-21T20:54:24Z", "lat": 18.701213, "lon": 99.045454, "ele": 304.1, "text": "", "event": "Manual Point"},
    # 8.102 Train sub-point 102 (03:58 ICT = 20:58:40 UTC Dec 21)
    {"time": "2026-12-21T20:58:40Z", "lat": 18.767879, "lon": 99.017209, "ele": 307.6, "text": "", "event": "Manual Point"},

    # 9. Arrived Chiang Mai Train Station (04:00 ICT = 21:00 UTC Dec 21)
    {"time": "2026-12-21T21:00:00Z", "lat": 18.783600, "lon": 99.016900, "ele": 308.0, "text": "", "event": "Manual Point"},
    # 9b. Departed Chiang Mai Train Station by bike (13:45 ICT = 06:45 UTC Dec 22)
    {"time": "2026-12-22T06:45:00Z", "lat": 18.7836, "lon": 99.0169, "ele": 308.0, "text": "", "event": "Manual Point"},
    
    # 10. Checked in at Chiang Mai accommodation (14:00 ICT = 07:00 UTC Dec 22)
    {"time": "2026-12-22T07:00:00Z", "lat": 18.793861, "lon": 98.993083, "ele": 311.0, "text": "", "event": "Manual Point"},
    
    # 11. Departed Tha Ton pier on Kok River boat (26 Dec 13:43:45 NZDT = 00:43:45 UTC)
    {"time": "2026-12-26T00:43:45Z", "lat": 20.061131, "lon": 99.362883, "ele": 455.0, "text": "", "event": "Manual Point"},
    
    # 12. Laos Guide 1 (11:37 ICT = 2026-12-31T04:37:28Z Dec 31)
    {"time": "2026-12-31T04:37:28Z", "lat": 20.373245, "lon": 100.782331, "ele": 664.1, "text": "", "event": "Manual Point"},
    # 12a. Laos Guide 1 (12:08 ICT = 2026-12-31T05:08:23Z Dec 31)
    {"time": "2026-12-31T05:08:23Z", "lat": 20.382249, "lon": 100.809042, "ele": 699.3, "text": "", "event": "Manual Point"},
    # 12b. Laos Guide 1 (12:16 ICT = 2026-12-31T05:16:04Z Dec 31)
    {"time": "2026-12-31T05:16:04Z", "lat": 20.387778, "lon": 100.812857, "ele": 708.1, "text": "", "event": "Manual Point"},
    # 12c. Laos Guide 1 (12:33 ICT = 2026-12-31T05:33:22Z Dec 31)
    {"time": "2026-12-31T05:33:22Z", "lat": 20.392658, "lon": 100.827775, "ele": 727.7, "text": "", "event": "Manual Point"},
    # 12d. Laos Guide 1 (12:47 ICT = 2026-12-31T05:47:06Z Dec 31)
    {"time": "2026-12-31T05:47:06Z", "lat": 20.401221, "lon": 100.836795, "ele": 743.4, "text": "", "event": "Manual Point"},
    # 12e. Laos Guide 1 (13:04 ICT = 2026-12-31T06:04:22Z Dec 31)
    {"time": "2026-12-31T06:04:22Z", "lat": 20.406965, "lon": 100.851484, "ele": 763.1, "text": "", "event": "Manual Point"},
    # 12f. Laos Guide 1 (13:13 ICT = 2026-12-31T06:13:58Z Dec 31)
    {"time": "2026-12-31T06:13:58Z", "lat": 20.415203, "lon": 100.851947, "ele": 774.0, "text": "", "event": "Manual Point"},
    # 12g. Laos Guide 1 (13:23 ICT = 2026-12-31T06:23:46Z Dec 31)
    {"time": "2026-12-31T06:23:46Z", "lat": 20.418345, "lon": 100.860275, "ele": 785.1, "text": "", "event": "Manual Point"},
    # 12h. Laos Guide 1 (13:27 ICT = 2026-12-31T06:27:49Z Dec 31)
    {"time": "2026-12-31T06:27:49Z", "lat": 20.417044, "lon": 100.863745, "ele": 789.8, "text": "", "event": "Manual Point"},
    # 12i. Laos Guide 1 (13:40 ICT = 2026-12-31T06:40:28Z Dec 31)
    {"time": "2026-12-31T06:40:28Z", "lat": 20.427015, "lon": 100.868489, "ele": 804.2, "text": "", "event": "Manual Point"},
    # 12j. Laos Guide 1 (13:50 ICT = 2026-12-31T06:50:11Z Dec 31)
    {"time": "2026-12-31T06:50:11Z", "lat": 20.432976, "lon": 100.874622, "ele": 815.2, "text": "", "event": "Manual Point"},
    # 12k. Laos Guide 1 (14:02 ICT = 2026-12-31T07:02:06Z Dec 31)
    {"time": "2026-12-31T07:02:06Z", "lat": 20.433081, "lon": 100.885611, "ele": 828.8, "text": "", "event": "Manual Point"},
    # 12l. Laos Guide 1 (14:15 ICT = 2026-12-31T07:15:30Z Dec 31)
    {"time": "2026-12-31T07:15:30Z", "lat": 20.441533, "lon": 100.894059, "ele": 844.1, "text": "", "event": "Manual Point"},
    # 12m. Laos Guide 1 (14:29 ICT = 2026-12-31T07:29:03Z Dec 31)
    {"time": "2026-12-31T07:29:03Z", "lat": 20.450527, "lon": 100.901930, "ele": 859.5, "text": "", "event": "Manual Point"},
    # 12n. Laos Guide 1 (14:39 ICT = 2026-12-31T07:39:37Z Dec 31)
    {"time": "2026-12-31T07:39:37Z", "lat": 20.459308, "lon": 100.899389, "ele": 871.6, "text": "", "event": "Manual Point"},
    # 12o. Laos Guide 1 (14:49 ICT = 2026-12-31T07:49:44Z Dec 31)
    {"time": "2026-12-31T07:49:44Z", "lat": 20.466352, "lon": 100.904946, "ele": 883.1, "text": "", "event": "Manual Point"},
    # 12p. Laos Guide 1 (15:00 ICT = 2026-12-31T08:00:11Z Dec 31)
    {"time": "2026-12-31T08:00:11Z", "lat": 20.475241, "lon": 100.904025, "ele": 894.9, "text": "", "event": "Manual Point"},
    # 12q. Laos Guide 1 (15:23 ICT = 2026-12-31T08:23:49Z Dec 31)
    {"time": "2026-12-31T08:23:49Z", "lat": 20.489327, "lon": 100.919888, "ele": 921.8, "text": "", "event": "Manual Point"},
    # 12r. Laos Guide 1 (15:45 ICT = 2026-12-31T08:45:17Z Dec 31)
    {"time": "2026-12-31T08:45:17Z", "lat": 20.496148, "lon": 100.938412, "ele": 946.4, "text": "", "event": "Manual Point"},
    # 12s. Laos Guide 1 (16:06 ICT = 2026-12-31T09:06:37Z Dec 31)
    {"time": "2026-12-31T09:06:37Z", "lat": 20.507306, "lon": 100.953934, "ele": 970.8, "text": "", "event": "Manual Point"},
    # 12t. Laos Guide 1 (16:20 ICT = 2026-12-31T09:20:23Z Dec 31)
    {"time": "2026-12-31T09:20:23Z", "lat": 20.519124, "lon": 100.954177, "ele": 986.5, "text": "", "event": "Manual Point"},
    # 12u. Laos Guide 1 (16:28 ICT = 2026-12-31T09:28:03Z Dec 31)
    {"time": "2026-12-31T09:28:03Z", "lat": 20.524977, "lon": 100.957309, "ele": 995.2, "text": "", "event": "Manual Point"},
    # 12v. Laos Guide 1 (16:44 ICT = 2026-12-31T09:44:45Z Dec 31)
    {"time": "2026-12-31T09:44:45Z", "lat": 20.531150, "lon": 100.970980, "ele": 1014.3, "text": "", "event": "Manual Point"},
    # 12w. Laos Guide 1 (16:51 ICT = 2026-12-31T09:51:01Z Dec 31)
    {"time": "2026-12-31T09:51:01Z", "lat": 20.535810, "lon": 100.974692, "ele": 1021.4, "text": "", "event": "Manual Point"},
    # 12x. Laos Guide 1 (16:56 ICT = 2026-12-31T09:56:19Z Dec 31)
    {"time": "2026-12-31T09:56:19Z", "lat": 20.540257, "lon": 100.973423, "ele": 1027.5, "text": "", "event": "Manual Point"},
    
    # 13. Arrived Laos camp 1 (17:00 ICT = 10:00 UTC Dec 31)
    {"time": "2026-12-31T10:00:00Z", "lat": 20.543020, "lon": 100.975306, "ele": 1038.0, "text": "", "event": "Manual Point"},
    
    # 14. Arrived Vieng Phoukha (11:30 ICT = 04:30 UTC Jan 1)
    {"time": "2027-01-01T04:30:00Z", "lat": 20.672522, "lon": 101.064309, "ele": 667.0, "text": "", "event": "Manual Point"},
]
