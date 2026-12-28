# Observation 2 — NOAA SWPC Planetary K Index

**Date:** 2026-12-28
**System observed:** NOAA Space Weather Prediction Center (SWPC) — Planetary K Index (Kp)
**Industry:** Observability / Security (#46)
**Country:** Global space

## Dataset
- Source: NOAA SWPC planetary K index product
- Link: https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json
- Raw file: data/swpc-kp-2026-12-21-28.json (4408 bytes, 57 records, 2026-12-21 to 2026-12-28)

## Live reading
- Latest Kp: **1.00** (2026-12-28T00:00 UTC)
- Max Kp (7-day window): **5.67** on 2026-12-24 at 03:00 UTC and 18:00 UTC
- Readings ≥ 5 (G1 minor storm threshold): **3** (Dec 24 03:00 Kp 5.67, Dec 24 15:00 Kp 5.33, Dec 24 18:00 Kp 5.67)
- Min Kp: **0.33**
- Total records: 57 (3-hour cadence, 7 days)

## Anomaly found
Kp spiked to 5.67 (G1 minor geomagnetic storm) on December 24 with 3 readings ≥ 5, then collapsed to 1.00 by December 28 — a 5.67× drop in 4 days. The storm was confined to a single day (Dec 24) and self-resolved. Current conditions are quiet but the storm window has passed.

## Risk level
**MEDIUM** — G1 minor storm occurred on Dec 24 (3 readings ≥ 5); current Kp 1.00 is quiet. Risk is retrospective (storm already happened) and prospective (next CME could repeat).

## Chief decision
Satellite operators should have activated storm protocols on Dec 24. Conditions are now safe to resume normal operations. Continue monitoring for next CME arrival.

## 5 thinking skills
1. **Observation** — Pulled 57 Kp records over 7 days and identified latest, max, min, and threshold crossings.
2. **Trend analysis** — Tracked Kp from 5.67 (Dec 24) down to 1.00 (Dec 28), a 5.67× decline over 4 days.
3. **Anomaly detection** — Flagged Dec 24 as the sole storm day with 3 readings ≥ G1 threshold.
4. **Risk assessment** — Scored current risk as MEDIUM (storm occurred, conditions now quiet, next CME unknown).
5. **Decision** — Resume normal satellite ops; maintain CME watch.

## Key insight
The storm was short-lived (single day, Dec 24) and self-resolving; no sustained geomagnetic disturbance. The rapid decay from 5.67 to 1.00 indicates the driving CME has passed Earth.

## Decision
Resume normal satellite operations. Maintain 3-hour Kp monitoring for next CME.

## Risk killed
Prolonged outage risk — storm did not persist beyond Dec 24; operations can normalize. Eliminated the risk of an extended satellite communication blackout.

## Named specialist
Space Weather Observatory Specialist

---
*Live data verified: 57 records, max Kp 5.67, latest Kp 1.00, all values from script output on 2026-12-28.*
