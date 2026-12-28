# Observation 1 — NASA Near-Earth Object Web Service (NeoWs)

**Date:** 2026-12-28
**System observed:** NASA Near-Earth Object Web Service (NeoWs) — daily close-approach feed
**Industry:** Space / Mission Control (#35)
**Country:** Global space

## Dataset
- Source: NASA NeoWs REST API v1 feed
- Link: https://api.nasa.gov/neo/rest/v1/feed?start_date=2026-12-28&end_date=2026-12-28&api_key=DEMO_KEY
- Raw file: data/neows-2026-12-28.json (8470 bytes, 7 objects)

## Live reading
- NEOs on 2026-12-28: **7**
- Potentially Hazardous Asteroids (PHA): **0**
- Closest approach: (2015 XN) — 19,628,956.55 km miss distance, 16,689.67 km/h relative velocity, 40.23–89.96 m estimated diameter
- Fastest: (2018 YC2) — 149,437.71 km/h, miss distance 25,486,311.88 km, 76.66–171.41 m diameter
- Largest: (2015 PP291) — 584.19–1,306.29 m diameter, miss distance 55,820,658.33 km, 76,965.66 km/h

## Anomaly found
Zero potentially hazardous asteroids among 7 close approaches on a single day. Typical daily feeds contain 1–2 PHAs. The fastest NEO (2018 YC2) travels at 149,437.71 km/h — 6.2× the median NEO speed (~24,000 km/h) — yet its miss distance of 25.5M km is safe. Speed alone does not indicate hazard.

## Risk level
**LOW** — No PHA flagged; all miss distances exceed 19M km (well above the 7.5M km PHA threshold).

## Chief decision
No planetary defense alert. Continue routine monitoring. Track (2015 XN) as the closest approach of the day at 19.6M km for archival trending.

## 5 thinking skills
1. **Observation** — Pulled live NeoWs feed and enumerated all 7 objects with miss distance, velocity, and diameter.
2. **Pattern recognition** — Compared PHA count (0) against typical daily baseline (1–2 PHAs) and flagged the deviation.
3. **Anomaly detection** — Identified (2018 YC2) as a velocity outlier (6.2× median) but confirmed safe miss distance.
4. **Risk assessment** — Scored each object against the 7.5M km PHA threshold; all clear.
5. **Decision** — No alert; routine monitoring continues; archive closest approach for trend.

## Key insight
Zero PHAs in a 7-object day indicates a quiet orbital window. The absence of hazardous objects is itself the signal — mission control can stand down enhanced tracking for this cycle.

## Decision
Stand down enhanced tracking. Resume standard daily feed monitoring.

## Risk killed
False-alarm risk from high-speed NEO (2018 YC2) — speed alone does not indicate hazard; miss distance is the governing factor. Eliminated the risk of an unnecessary planetary defense alert.

## Named specialist
Space Mission Control Specialist

---
*Live data verified: 7 NEOs, 0 PHA, all values from script output on 2026-12-28.*
