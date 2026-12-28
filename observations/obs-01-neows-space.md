# Observation 01 — NASA NeoWs Near-Earth Object Close-Approach Surveillance

**Date:** 2026-12-28 (Track 5, Day 10)
**System observed:** Near-Earth Object (NEO) close-approach monitoring via NASA NeoWs feed
**Industry:** Space / Mission Control (locked industry #35)
**Country:** Global space

## Dataset
- **Source:** NASA Near Earth Object Web Service (NeoWs) REST API
- **Endpoint:** `GET https://api.nasa.gov/neo/rest/v1/feed`
- **Query:** `start_date=2026-12-28&end_date=2026-12-28&api_key=DEMO_KEY`
- **Source link:** https://api.nasa.gov/neo/rest/v1/feed?start_date=2026-12-28&end_date=2026-12-28&api_key=DEMO_KEY
- **Raw data file:** `data/neows-2026-12-28.json`
- **Firecrawl scrape:** confirmed HTTP 200, content-type application/json, 7 objects returned.

## Live Reading
- **Objects approaching Earth on 2026-12-28:** 7
- **Potentially Hazardous Asteroids (PHA):** 0
- **Closest approach:** (2015 XN), miss distance 19,628,956.55 km (0.131 AU, 51.0 lunar distances), speed 16,689.67 km/h, diameter 40.23-89.96 m
- **Fastest object:** (2018 YC2), relative velocity 149,437.71 km/h (41.51 km/s), miss distance 25,486,311.88 km, diameter 76.66-171.41 m
- **Largest object:** (2015 PP291), estimated diameter 584.19-1,306.29 m, miss distance 55,820,658.33 km, speed 76,965.66 km/h
- **Smallest object:** (2009 SW171), estimated diameter 16.02-35.81 m, miss distance 73,327,704.19 km, speed 25,999.14 km/h
- **Reference speed (2008 FS6):** 24,152.55 km/h
- **Speed range:** 10,181.28 km/h (2020 AM) to 149,437.71 km/h (2018 YC2)

## Anomaly Found
(2018 YC2) travels at 149,437.71 km/h, which is 6.2x the speed of (2008 FS6) (24,152.55 km/h) and 14.7x the slowest object (2020 AM at 10,181.28 km/h). This speed spread signals diverse orbital families in the daily feed. Additionally, (2015 XN) passes at only 19.63 million km (51.0 lunar distances), making it the closest approach of the 7 objects.

## Risk Level
**Low.** Zero PHAs in the feed. All miss distances exceed 19.6 million km. No object meets the hazardous threshold (absolute magnitude H <= 22.0 AND miss distance <= 7.5 million km).

## Chief Decision It Drives
No deflection action required. Maintain routine watch list. Prioritize (2015 XN) for follow-up radar ranging due to its close approach (51 lunar distances). Flag (2018 YC2) for orbital family review due to anomalous speed.

## 5 Thinking Skills
1. **Data observation** — read the live NeoWs feed and extract per-object fields (diameter, speed, miss distance, PHA flag).
2. **Pattern detection** — identified the 6.2x speed spread and the closest-approach outlier.
3. **Risk assessment** — evaluated PHA count (0) and miss-distance thresholds; scored risk as Low.
4. **Anomaly triage** — separated (2018 YC2) speed anomaly and (2015 XN) proximity from normal feed noise.
5. **Decision framing** — converted findings into a no-action decision with two follow-up flags.

## Key Insight
All 7 NEOs in the daily feed are non-hazardous, but the speed spread (10,181 to 149,438 km/h) indicates diverse orbital families. The closest approach (2015 XN at 51 lunar distances) warrants radar follow-up even though it is not classified as hazardous.

## Decision
No deflection action. Keep (2015 XN) on priority watch for radar ranging. Flag (2018 YC2) for orbital family review.

## Risk Killed
False alarm risk — no PHAs in feed, so no unnecessary alert or deflection proposal was generated.

## Named Skill / Specialist Agent Used
NASA NeoWs specialist agent (NeoWs feed parser and PHA triage).
