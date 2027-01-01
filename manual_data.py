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

MANUAL_POINTS = [
    # 0. Trip Start at Wellington Airport (04:00 NZDT Nov 22 = 15:00 UTC Nov 21)
    {
        "time": "2026-11-21T15:00:00Z",
        "lat": -41.3268,
        "lon": 174.8069,
        "ele": 13.0,
        "text": "",
        "event": "Trip Start - Wellington Airport",
    },
    # 1. Left Adelaide accommodation (06:10 ACDT = 19:40 UTC Dec 14)
    {
        "time": "2026-12-14T19:40:00Z",
        "lat": -34.926288,
        "lon": 138.595276,
        "ele": 40.0,
        "text": "",
        "event": "Manual Point",
    },
    # 2. Arrived Adelaide Airport (06:30 ACDT = 20:00 UTC Dec 14) & Departed 4h later (10:30 ACDT = 00:00 UTC Dec 15)
    {
        "time": "2026-12-14T20:00:00Z",
        "lat": -34.9450,
        "lon": 138.5306,
        "ele": 6.0,
        "text": "",
        "event": "Manual Point",
    },
    {
        "time": "2026-12-15T00:00:00Z",
        "lat": -34.9450,
        "lon": 138.5306,
        "ele": 6.0,
        "text": "",
        "event": "Manual Point",
    },
    # 3. Layover at Kuala Lumpur International Airport (17:30 MYT = 09:30 UTC Dec 15, depart 12:30 UTC)
    {
        "time": "2026-12-15T09:30:00Z",
        "lat": 2.7456,
        "lon": 101.7099,
        "ele": 21.0,
        "text": "",
        "event": "Manual Point",
    },
    {
        "time": "2026-12-15T12:30:00Z",
        "lat": 2.7456,
        "lon": 101.7099,
        "ele": 21.0,
        "text": "",
        "event": "Manual Point",
    },
    # 4. Arrived Suvarnabhumi Airport Bangkok (21:30 ICT = 14:30 UTC Dec 15)
    {
        "time": "2026-12-15T14:30:00Z",
        "lat": 13.6900,
        "lon": 100.7501,
        "ele": 2.0,
        "text": "",
        "event": "Manual Point",
    },
    # 5. Arrived Grand BS Airport Hotel Suvarnabhumi via taxi (22:30 ICT = 15:30 UTC Dec 15)
    {
        "time": "2026-12-15T15:30:00Z",
        "lat": 13.7222,
        "lon": 100.7525,
        "ele": 3.0,
        "text": "",
        "event": "Manual Point",
    },
    # 6. Departed Jomtien via taxi (08:00 ICT = 01:00 UTC Dec 21)
    {
        "time": "2026-12-21T01:00:00Z",
        "lat": 12.891722,
        "lon": 100.883833,
        "ele": 5.0,
        "text": "",
        "event": "Manual Point",
    },
    # 6a. Sub-point 1 (08:06 ICT = 01:06:40 UTC Dec 21)
    {
        "time": "2026-12-21T01:06:40Z",
        "lat": 12.945354,
        "lon": 100.904629,
        "ele": 15.0,
        "text": "",
        "event": "Manual Point",
    },
    # 6b. Sub-point 2 (08:15 ICT = 01:15:29 UTC Dec 21)
    {
        "time": "2026-12-21T01:15:29Z",
        "lat": 12.965752,
        "lon": 100.979663,
        "ele": 30.0,
        "text": "",
        "event": "Manual Point",
    },
    # 6c. Sub-point 3 (08:33 ICT = 01:33:16 UTC Dec 21)
    {
        "time": "2026-12-21T01:33:16Z",
        "lat": 13.118858,
        "lon": 100.984000,
        "ele": 35.0,
        "text": "",
        "event": "Manual Point",
    },
    # 6d. Sub-point 4 (08:54 ICT = 01:54:27 UTC Dec 21)
    {
        "time": "2026-12-21T01:54:27Z",
        "lat": 13.300834,
        "lon": 100.996624,
        "ele": 20.0,
        "text": "",
        "event": "Manual Point",
    },
    # 6e. Sub-point 5 (09:17 ICT = 02:17:47 UTC Dec 21)
    {
        "time": "2026-12-21T02:17:47Z",
        "lat": 13.495732,
        "lon": 101.046996,
        "ele": 10.0,
        "text": "",
        "event": "Manual Point",
    },
    # 6f. Sub-point 6 (09:32 ICT = 02:32:47 UTC Dec 21)
    {
        "time": "2026-12-21T02:32:47Z",
        "lat": 13.595013,
        "lon": 100.962036,
        "ele": 6.0,
        "text": "",
        "event": "Manual Point",
    },
    # 6g. Sub-point 7 (09:49 ICT = 02:49:44 UTC Dec 21)
    {
        "time": "2026-12-21T02:49:44Z",
        "lat": 13.675484,
        "lon": 100.836697,
        "ele": 4.0,
        "text": "",
        "event": "Manual Point",
    },
    # 6h. Sub-point 8 (09:57 ICT = 02:57:22 UTC Dec 21)
    {
        "time": "2026-12-21T02:57:22Z",
        "lat": 13.733913,
        "lon": 100.805716,
        "ele": 4.0,
        "text": "",
        "event": "Manual Point",
    },
    # 6i. Sub-point 9 (10:19 ICT = 03:19:08 UTC Dec 21)
    {
        "time": "2026-12-21T03:19:08Z",
        "lat": 13.742973,
        "lon": 100.613085,
        "ele": 5.0,
        "text": "",
        "event": "Manual Point",
    },
    # 7. Arrived Bangkok Train Station (Hua Lamphong) (10:30 ICT = 03:30 UTC Dec 21)
    {
        "time": "2026-12-21T03:30:00Z",
        "lat": 13.739446,
        "lon": 100.516775,
        "ele": 4.0,
        "text": "",
        "event": "Manual Point",
    },
    # 8. Departed Bangkok Train Station (Hua Lamphong) on train (14:30 ICT = 07:30 UTC Dec 21)
    {
        "time": "2026-12-21T07:30:00Z",
        "lat": 13.739446,
        "lon": 100.516775,
        "ele": 4.0,
        "text": "",
        "event": "Manual Point",
    },
    # 8a. Train sub-point 1 (14:57 ICT = 07:57:46 UTC Dec 21)
    {
        "time": "2026-12-21T07:57:46Z",
        "lat": 13.936650,
        "lon": 100.608259,
        "ele": 6.0,
        "text": "",
        "event": "Manual Point",
    },
    # 8b. Train sub-point 2 (15:54 ICT = 08:54:16 UTC Dec 21)
    {
        "time": "2026-12-21T08:54:16Z",
        "lat": 14.376199,
        "lon": 100.587741,
        "ele": 8.0,
        "text": "",
        "event": "Manual Point",
    },
    # 8c. Train sub-point 3 (16:31 ICT = 09:31:51 UTC Dec 21)
    {
        "time": "2026-12-21T09:31:51Z",
        "lat": 14.636068,
        "lon": 100.727160,
        "ele": 15.0,
        "text": "",
        "event": "Manual Point",
    },
    # 8d. Train sub-point 4 (18:38 ICT = 11:38:48 UTC Dec 21)
    {
        "time": "2026-12-21T11:38:48Z",
        "lat": 15.467593,
        "lon": 100.173307,
        "ele": 25.0,
        "text": "",
        "event": "Manual Point",
    },
    # 8e. Train sub-point 5 (20:25 ICT = 13:25:45 UTC Dec 21)
    {
        "time": "2026-12-21T13:25:45Z",
        "lat": 16.263306,
        "lon": 100.429856,
        "ele": 38.0,
        "text": "",
        "event": "Manual Point",
    },
    # 8f. Train sub-point 6 (21:39 ICT = 14:39:53 UTC Dec 21)
    {
        "time": "2026-12-21T14:39:53Z",
        "lat": 16.818595,
        "lon": 100.264899,
        "ele": 45.0,
        "text": "",
        "event": "Manual Point",
    },
    # 8g. Train sub-point 7 (22:34 ICT = 15:34:46 UTC Dec 21)
    {
        "time": "2026-12-21T15:34:46Z",
        "lat": 17.205697,
        "lon": 100.075331,
        "ele": 58.0,
        "text": "",
        "event": "Manual Point",
    },
    # 8h. Train sub-point 8 (23:44 ICT = 16:44:35 UTC Dec 21)
    {
        "time": "2026-12-21T16:44:35Z",
        "lat": 17.747295,
        "lon": 100.127265,
        "ele": 95.0,
        "text": "",
        "event": "Manual Point",
    },
    # 8i. Train sub-point 9 (00:15 ICT = 17:15:26 UTC Dec 21)
    {
        "time": "2026-12-21T17:15:26Z",
        "lat": 17.977358,
        "lon": 100.054506,
        "ele": 165.0,
        "text": "",
        "event": "Manual Point",
    },
    # 8j. Train sub-point 10 (00:47 ICT = 17:47:18 UTC Dec 21)
    {
        "time": "2026-12-21T17:47:18Z",
        "lat": 18.127563,
        "lon": 99.846773,
        "ele": 210.0,
        "text": "",
        "event": "Manual Point",
    },
    # 8k. Train sub-point 11 (01:09 ICT = 18:09:27 UTC Dec 21)
    {
        "time": "2026-12-21T18:09:27Z",
        "lat": 18.299832,
        "lon": 99.857096,
        "ele": 265.0,
        "text": "",
        "event": "Manual Point",
    },
    # 8l. Train sub-point 12 (01:51 ICT = 18:51:06 UTC Dec 21)
    {
        "time": "2026-12-21T18:51:06Z",
        "lat": 18.193382,
        "lon": 99.534401,
        "ele": 240.0,
        "text": "",
        "event": "Manual Point",
    },
    # 8m. Train sub-point 13 (02:30 ICT = 19:30:06 UTC Dec 21)
    {
        "time": "2026-12-21T19:30:06Z",
        "lat": 18.370985,
        "lon": 99.274784,
        "ele": 410.0,
        "text": "",
        "event": "Manual Point",
    },
    # 8n. Train sub-point 14 (02:49 ICT = 19:49:30 UTC Dec 21)
    {
        "time": "2026-12-21T19:49:30Z",
        "lat": 18.521130,
        "lon": 99.257432,
        "ele": 575.0,
        "text": "",
        "event": "Manual Point",
    },
    # 8o. Train sub-point 15 (03:16 ICT = 20:16:19 UTC Dec 21)
    {
        "time": "2026-12-21T20:16:19Z",
        "lat": 18.445016,
        "lon": 99.052355,
        "ele": 295.0,
        "text": "",
        "event": "Manual Point",
    },
    # 9. Arrived Chiang Mai Train Station (04:00 ICT = 21:00 UTC Dec 21)
    {
        "time": "2026-12-21T21:00:00Z",
        "lat": 18.783600,
        "lon": 99.016900,
        "ele": 308.0,
        "text": "",
        "event": "Manual Point",
    },
    # 9b. Departed Chiang Mai Train Station by bike (13:45 ICT = 06:45 UTC Dec 22)
    {
        "time": "2026-12-22T06:45:00Z",
        "lat": 18.7836,
        "lon": 99.0169,
        "ele": 308.0,
        "text": "",
        "event": "Manual Point",
    },
    # 10. Checked in at Chiang Mai accommodation (14:00 ICT = 07:00 UTC Dec 22)
    {
        "time": "2026-12-22T07:00:00Z",
        "lat": 18.793861,
        "lon": 98.993083,
        "ele": 311.0,
        "text": "",
        "event": "Manual Point",
    },
        # 11. Departed Tha Ton pier on Kok River boat (26 Dec 13:43:45 NZDT = 00:43:45 UTC)
    {
        "time": "2026-12-26T00:43:45Z",
        "lat": 20.061131,
        "lon": 99.362883,
        "ele": 455.0,
        "text": "",
        "event": "Manual Point",
    },
        # 12a. Laos Guide 1 (14:48 ICT = 07:48:26 UTC Dec 31)
    {
        "time": "2026-12-31T07:48:26Z",
        "lat": 20.373245,
        "lon": 100.782331,
        "ele": 664.1,
        "text": "",
        "event": "Manual Point",
    },
    # 12b. Laos Guide 2 (15:01 ICT = 08:01:07 UTC Dec 31)
    {
        "time": "2026-12-31T08:01:07Z",
        "lat": 20.382249,
        "lon": 100.809042,
        "ele": 699.3,
        "text": "",
        "event": "Manual Point",
    },
    # 12c. Laos Guide 3 (15:04 ICT = 08:04:16 UTC Dec 31)
    {
        "time": "2026-12-31T08:04:16Z",
        "lat": 20.387778,
        "lon": 100.812857,
        "ele": 708.1,
        "text": "",
        "event": "Manual Point",
    },
    # 12d. Laos Guide 4 (15:11 ICT = 08:11:21 UTC Dec 31)
    {
        "time": "2026-12-31T08:11:21Z",
        "lat": 20.392658,
        "lon": 100.827775,
        "ele": 727.7,
        "text": "",
        "event": "Manual Point",
    },
    # 12e. Laos Guide 5 (15:16 ICT = 08:16:59 UTC Dec 31)
    {
        "time": "2026-12-31T08:16:59Z",
        "lat": 20.401221,
        "lon": 100.836795,
        "ele": 743.4,
        "text": "",
        "event": "Manual Point",
    },
    # 12f. Laos Guide 6 (15:24 ICT = 08:24:03 UTC Dec 31)
    {
        "time": "2026-12-31T08:24:03Z",
        "lat": 20.406965,
        "lon": 100.851484,
        "ele": 763.1,
        "text": "",
        "event": "Manual Point",
    },
    # 12g. Laos Guide 7 (15:27 ICT = 08:27:59 UTC Dec 31)
    {
        "time": "2026-12-31T08:27:59Z",
        "lat": 20.415203,
        "lon": 100.851947,
        "ele": 774.0,
        "text": "",
        "event": "Manual Point",
    },
    # 12h. Laos Guide 8 (15:32 ICT = 08:32:00 UTC Dec 31)
    {
        "time": "2026-12-31T08:32:00Z",
        "lat": 20.418345,
        "lon": 100.860275,
        "ele": 785.1,
        "text": "",
        "event": "Manual Point",
    },
    # 12i. Laos Guide 9 (15:33 ICT = 08:33:39 UTC Dec 31)
    {
        "time": "2026-12-31T08:33:39Z",
        "lat": 20.417044,
        "lon": 100.863745,
        "ele": 789.8,
        "text": "",
        "event": "Manual Point",
    },
    # 12j. Laos Guide 10 (15:38 ICT = 08:38:51 UTC Dec 31)
    {
        "time": "2026-12-31T08:38:51Z",
        "lat": 20.427015,
        "lon": 100.868489,
        "ele": 804.2,
        "text": "",
        "event": "Manual Point",
    },
    # 12k. Laos Guide 11 (15:42 ICT = 08:42:49 UTC Dec 31)
    {
        "time": "2026-12-31T08:42:49Z",
        "lat": 20.432976,
        "lon": 100.874622,
        "ele": 815.2,
        "text": "",
        "event": "Manual Point",
    },
    # 12l. Laos Guide 12 (15:47 ICT = 08:47:43 UTC Dec 31)
    {
        "time": "2026-12-31T08:47:43Z",
        "lat": 20.433081,
        "lon": 100.885611,
        "ele": 828.8,
        "text": "",
        "event": "Manual Point",
    },
    # 12m. Laos Guide 13 (15:53 ICT = 08:53:12 UTC Dec 31)
    {
        "time": "2026-12-31T08:53:12Z",
        "lat": 20.441533,
        "lon": 100.894059,
        "ele": 844.1,
        "text": "",
        "event": "Manual Point",
    },
    # 12n. Laos Guide 14 (15:58 ICT = 08:58:45 UTC Dec 31)
    {
        "time": "2026-12-31T08:58:45Z",
        "lat": 20.450527,
        "lon": 100.901930,
        "ele": 859.5,
        "text": "",
        "event": "Manual Point",
    },
    # 12o. Laos Guide 15 (16:03 ICT = 09:03:05 UTC Dec 31)
    {
        "time": "2026-12-31T09:03:05Z",
        "lat": 20.459308,
        "lon": 100.899389,
        "ele": 871.6,
        "text": "",
        "event": "Manual Point",
    },
    # 12p. Laos Guide 16 (16:07 ICT = 09:07:13 UTC Dec 31)
    {
        "time": "2026-12-31T09:07:13Z",
        "lat": 20.466352,
        "lon": 100.904946,
        "ele": 883.1,
        "text": "",
        "event": "Manual Point",
    },
    # 12q. Laos Guide 17 (16:11 ICT = 09:11:30 UTC Dec 31)
    {
        "time": "2026-12-31T09:11:30Z",
        "lat": 20.475241,
        "lon": 100.904025,
        "ele": 894.9,
        "text": "",
        "event": "Manual Point",
    },
    # 12r. Laos Guide 18 (16:21 ICT = 09:21:11 UTC Dec 31)
    {
        "time": "2026-12-31T09:21:11Z",
        "lat": 20.489327,
        "lon": 100.919888,
        "ele": 921.8,
        "text": "",
        "event": "Manual Point",
    },
    # 12s. Laos Guide 19 (16:29 ICT = 09:29:59 UTC Dec 31)
    {
        "time": "2026-12-31T09:29:59Z",
        "lat": 20.496148,
        "lon": 100.938412,
        "ele": 946.4,
        "text": "",
        "event": "Manual Point",
    },
    # 12t. Laos Guide 20 (16:38 ICT = 09:38:44 UTC Dec 31)
    {
        "time": "2026-12-31T09:38:44Z",
        "lat": 20.507306,
        "lon": 100.953934,
        "ele": 970.8,
        "text": "",
        "event": "Manual Point",
    },
    # 12u. Laos Guide 21 (16:44 ICT = 09:44:22 UTC Dec 31)
    {
        "time": "2026-12-31T09:44:22Z",
        "lat": 20.519124,
        "lon": 100.954177,
        "ele": 986.5,
        "text": "",
        "event": "Manual Point",
    },
    # 12v. Laos Guide 22 (16:47 ICT = 09:47:31 UTC Dec 31)
    {
        "time": "2026-12-31T09:47:31Z",
        "lat": 20.524977,
        "lon": 100.957309,
        "ele": 995.2,
        "text": "",
        "event": "Manual Point",
    },
    # 12w. Laos Guide 23 (16:54 ICT = 09:54:21 UTC Dec 31)
    {
        "time": "2026-12-31T09:54:21Z",
        "lat": 20.531150,
        "lon": 100.970980,
        "ele": 1014.3,
        "text": "",
        "event": "Manual Point",
    },
    # 12x. Laos Guide 24 (16:56 ICT = 09:56:55 UTC Dec 31)
    {
        "time": "2026-12-31T09:56:55Z",
        "lat": 20.535810,
        "lon": 100.974692,
        "ele": 1021.4,
        "text": "",
        "event": "Manual Point",
    },
    # 12y. Laos Guide 25 (16:59 ICT = 09:59:06 UTC Dec 31)
    {
        "time": "2026-12-31T09:59:06Z",
        "lat": 20.540257,
        "lon": 100.973423,
        "ele": 1027.5,
        "text": "",
        "event": "Manual Point",
    },
    # 13. Arrived Laos camp (17:00 ICT = 10:00 UTC Dec 31)
    {
        "time": "2026-12-31T10:00:00Z",
        "lat": 20.543111,
        "lon": 100.975306,
        "ele": 1038.0,
        "text": "",
        "event": "Manual Point",
    },
]
