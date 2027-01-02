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
    # 8a. Train sub-point 1 (14:57 ICT = 07:57:46 UTC Dec 21)
    {"time": "2026-12-21T07:57:46Z", "lat": 13.936650, "lon": 100.608259, "ele": 6.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T08:16:36Z", "lat": 14.173925, "lon": 100.576992, "ele": 6.7, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T08:35:26Z", "lat": 14.277414, "lon": 100.589073, "ele": 7.3, "text": "", "event": "Manual Point"},
    # 8b. Train sub-point 2 (15:54 ICT = 08:54:16 UTC Dec 21)
    {"time": "2026-12-21T08:54:16Z", "lat": 14.376199, "lon": 100.587741, "ele": 8.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T09:06:47Z", "lat": 14.333660, "lon": 100.582448, "ele": 10.3, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T09:19:19Z", "lat": 14.456197, "lon": 100.728380, "ele": 12.7, "text": "", "event": "Manual Point"},
    # 8c. Train sub-point 3 (16:31 ICT = 09:31:51 UTC Dec 21)
    {"time": "2026-12-21T09:31:51Z", "lat": 14.636068, "lon": 100.727160, "ele": 15.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T10:03:35Z", "lat": 14.695974, "lon": 100.700881, "ele": 17.5, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T10:35:20Z", "lat": 14.790109, "lon": 100.617271, "ele": 20.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T11:07:04Z", "lat": 15.009908, "lon": 100.568962, "ele": 22.5, "text": "", "event": "Manual Point"},
    # 8d. Train sub-point 4 (18:38 ICT = 11:38:48 UTC Dec 21)
    {"time": "2026-12-21T11:38:48Z", "lat": 15.467593, "lon": 100.173307, "ele": 25.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T11:53:42Z", "lat": 15.225000, "lon": 100.362445, "ele": 26.9, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T12:08:36Z", "lat": 15.346504, "lon": 100.315427, "ele": 28.7, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T12:23:30Z", "lat": 15.588293, "lon": 100.176787, "ele": 30.6, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T12:38:24Z", "lat": 15.698756, "lon": 100.150143, "ele": 32.4, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T12:53:18Z", "lat": 15.724192, "lon": 100.205421, "ele": 34.3, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T13:08:12Z", "lat": 15.739137, "lon": 100.249875, "ele": 36.1, "text": "", "event": "Manual Point"},
    # 8e. Train sub-point 5 (20:25 ICT = 13:25:45 UTC Dec 21)
    {"time": "2026-12-21T13:25:45Z", "lat": 16.263306, "lon": 100.429856, "ele": 38.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T13:50:27Z", "lat": 15.983798, "lon": 100.351276, "ele": 40.3, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T14:15:10Z", "lat": 16.090479, "lon": 100.409451, "ele": 42.7, "text": "", "event": "Manual Point"},
    # 8f. Train sub-point 6 (21:39 ICT = 14:39:53 UTC Dec 21)
    {"time": "2026-12-21T14:39:53Z", "lat": 16.818595, "lon": 100.264899, "ele": 45.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T14:53:36Z", "lat": 16.518808, "lon": 100.328205, "ele": 48.3, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T15:07:19Z", "lat": 16.614357, "lon": 100.282513, "ele": 51.5, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T15:21:02Z", "lat": 16.719177, "lon": 100.263392, "ele": 54.8, "text": "", "event": "Manual Point"},
    # 8g. Train sub-point 7 (22:34 ICT = 15:34:46 UTC Dec 21)
    {"time": "2026-12-21T15:34:46Z", "lat": 17.205697, "lon": 100.075331, "ele": 58.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T15:58:02Z", "lat": 16.868595, "lon": 100.266664, "ele": 70.3, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T16:21:18Z", "lat": 17.082599, "lon": 100.176773, "ele": 82.7, "text": "", "event": "Manual Point"},
    # 8h. Train sub-point 8 (23:44 ICT = 16:44:35 UTC Dec 21)
    {"time": "2026-12-21T16:44:35Z", "lat": 17.747295, "lon": 100.127265, "ele": 95.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T16:54:52Z", "lat": 17.260684, "lon": 100.092375, "ele": 118.3, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T17:05:09Z", "lat": 17.369116, "lon": 100.075125, "ele": 141.7, "text": "", "event": "Manual Point"},
    # 8i. Train sub-point 9 (00:15 ICT = 17:15:26 UTC Dec 21)
    {"time": "2026-12-21T17:15:26Z", "lat": 17.977358, "lon": 100.054506, "ele": 165.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T17:19:57Z", "lat": 17.413251, "lon": 100.098103, "ele": 171.4, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T17:24:29Z", "lat": 17.478256, "lon": 100.109425, "ele": 177.9, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T17:29:00Z", "lat": 17.538053, "lon": 100.099728, "ele": 184.3, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T17:33:42Z", "lat": 17.635685, "lon": 100.099230, "ele": 190.7, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T17:38:14Z", "lat": 17.648021, "lon": 100.120931, "ele": 197.1, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T17:42:46Z", "lat": 17.772931, "lon": 100.107192, "ele": 203.6, "text": "", "event": "Manual Point"},
    # 8j. Train sub-point 10 (00:47 ICT = 17:47:18 UTC Dec 21)
    {"time": "2026-12-21T17:47:18Z", "lat": 18.127563, "lon": 99.846773, "ele": 210.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T17:50:59Z", "lat": 17.817766, "lon": 100.063994, "ele": 219.2, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T17:54:41Z", "lat": 17.831344, "lon": 100.044291, "ele": 228.3, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T17:58:22Z", "lat": 17.858722, "lon": 100.044983, "ele": 237.5, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T18:02:04Z", "lat": 17.874149, "lon": 100.038130, "ele": 246.7, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T18:05:45Z", "lat": 17.907782, "lon": 100.062358, "ele": 255.8, "text": "", "event": "Manual Point"},
    # 8k. Train sub-point 11 (01:09 ICT = 18:09:27 UTC Dec 21)
    {"time": "2026-12-21T18:09:27Z", "lat": 18.299832, "lon": 99.857096, "ele": 265.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T18:13:02Z", "lat": 17.925858, "lon": 100.059380, "ele": 262.9, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T18:16:37Z", "lat": 17.943247, "lon": 100.054602, "ele": 260.8, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T18:20:12Z", "lat": 17.956517, "lon": 100.058450, "ele": 258.8, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T18:23:47Z", "lat": 17.999541, "lon": 99.983289, "ele": 256.7, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T18:27:22Z", "lat": 18.015536, "lon": 99.952427, "ele": 254.6, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T18:30:57Z", "lat": 18.033008, "lon": 99.941269, "ele": 252.5, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T18:34:32Z", "lat": 18.036279, "lon": 99.921118, "ele": 250.4, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T18:38:07Z", "lat": 18.059468, "lon": 99.918436, "ele": 248.3, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T18:41:42Z", "lat": 18.086477, "lon": 99.922675, "ele": 246.3, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T18:45:17Z", "lat": 18.122353, "lon": 99.850463, "ele": 244.2, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T18:48:51Z", "lat": 18.148106, "lon": 99.859011, "ele": 242.1, "text": "", "event": "Manual Point"},
    # 8l. Train sub-point 12 (01:51 ICT = 18:51:06 UTC Dec 21)
    {"time": "2026-12-21T18:51:06Z", "lat": 18.193382, "lon": 99.534401, "ele": 240.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T18:53:46Z", "lat": 18.164821, "lon": 99.869309, "ele": 251.3, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T18:56:26Z", "lat": 18.209515, "lon": 99.869715, "ele": 262.7, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T18:59:06Z", "lat": 18.219318, "lon": 99.877867, "ele": 274.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T19:01:46Z", "lat": 18.246069, "lon": 99.875507, "ele": 285.3, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T19:04:26Z", "lat": 18.263518, "lon": 99.879366, "ele": 296.7, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T19:07:06Z", "lat": 18.268309, "lon": 99.870720, "ele": 308.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T19:09:46Z", "lat": 18.278967, "lon": 99.863284, "ele": 319.3, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T19:12:26Z", "lat": 18.290505, "lon": 99.867145, "ele": 330.7, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T19:15:06Z", "lat": 18.303332, "lon": 99.840910, "ele": 342.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T19:17:46Z", "lat": 18.296814, "lon": 99.824039, "ele": 353.3, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T19:20:26Z", "lat": 18.277539, "lon": 99.806744, "ele": 364.7, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T19:23:06Z", "lat": 18.267088, "lon": 99.765428, "ele": 376.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T19:25:46Z", "lat": 18.266076, "lon": 99.717013, "ele": 387.3, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T19:28:26Z", "lat": 18.253980, "lon": 99.700166, "ele": 398.7, "text": "", "event": "Manual Point"},
    # 8m. Train sub-point 13 (02:30 ICT = 19:30:06 UTC Dec 21)
    {"time": "2026-12-21T19:30:06Z", "lat": 18.370985, "lon": 99.274784, "ele": 410.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T19:34:57Z", "lat": 18.253074, "lon": 99.693439, "ele": 451.3, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T19:39:48Z", "lat": 18.253584, "lon": 99.671649, "ele": 492.5, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T19:44:39Z", "lat": 18.235243, "lon": 99.594022, "ele": 533.8, "text": "", "event": "Manual Point"},
    # 8n. Train sub-point 14 (02:49 ICT = 19:49:30 UTC Dec 21)
    {"time": "2026-12-21T19:49:30Z", "lat": 18.521130, "lon": 99.257432, "ele": 575.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T19:51:53Z", "lat": 18.277969, "lon": 99.475762, "ele": 549.5, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T19:54:16Z", "lat": 18.344095, "lon": 99.356113, "ele": 524.1, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T19:56:40Z", "lat": 18.367499, "lon": 99.332349, "ele": 498.6, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T19:59:03Z", "lat": 18.379610, "lon": 99.308007, "ele": 473.2, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:01:26Z", "lat": 18.364965, "lon": 99.287142, "ele": 447.7, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:03:49Z", "lat": 18.405090, "lon": 99.261940, "ele": 422.3, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:06:13Z", "lat": 18.430254, "lon": 99.267184, "ele": 396.8, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:08:36Z", "lat": 18.472226, "lon": 99.264499, "ele": 371.4, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:10:59Z", "lat": 18.504863, "lon": 99.265688, "ele": 345.9, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:13:22Z", "lat": 18.513200, "lon": 99.242205, "ele": 320.5, "text": "", "event": "Manual Point"},
    # 8o. Train sub-point 15 (03:16 ICT = 20:16:19 UTC Dec 21)
    {"time": "2026-12-21T20:16:19Z", "lat": 18.445016, "lon": 99.052355, "ele": 295.0, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:19:01Z", "lat": 18.513444, "lon": 99.223411, "ele": 295.8, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:21:44Z", "lat": 18.508305, "lon": 99.206961, "ele": 296.6, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:24:26Z", "lat": 18.479764, "lon": 99.178998, "ele": 297.4, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:27:09Z", "lat": 18.456681, "lon": 99.128203, "ele": 298.3, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:29:51Z", "lat": 18.455433, "lon": 99.085909, "ele": 299.1, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:32:34Z", "lat": 18.476898, "lon": 99.059108, "ele": 299.9, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:35:16Z", "lat": 18.501428, "lon": 99.059388, "ele": 300.7, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:37:59Z", "lat": 18.517319, "lon": 99.052147, "ele": 301.5, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:40:41Z", "lat": 18.532111, "lon": 99.051593, "ele": 302.3, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:43:24Z", "lat": 18.556415, "lon": 99.045046, "ele": 303.1, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:46:06Z", "lat": 18.581231, "lon": 99.022165, "ele": 303.9, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:48:49Z", "lat": 18.599419, "lon": 99.021271, "ele": 304.8, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:51:31Z", "lat": 18.630502, "lon": 99.040317, "ele": 305.6, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:54:14Z", "lat": 18.648659, "lon": 99.044586, "ele": 306.4, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:56:56Z", "lat": 18.701213, "lon": 99.045454, "ele": 307.2, "text": "", "event": "Manual Point"},
    {"time": "2026-12-21T20:58:28Z", "lat": 18.767879, "lon": 99.017209, "ele": 307.6, "text": "", "event": "Manual Point"},
    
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
