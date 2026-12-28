"""Tests for Track 5 Day 10 observation proofs."""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def test_neows_data_exists():
    path = os.path.join(BASE, "data", "neows-2026-12-28.json")
    assert os.path.exists(path), "NeoWs data file missing"
    d = json.load(open(path))
    assert d["element_count"] == 7, f"Expected 7 NEOs, got {d['element_count']}"
    neos = d["near_earth_objects"]["2026-12-28"]
    assert len(neos) == 7
    pha_count = sum(1 for n in neos if n["is_potentially_hazardous_asteroid"])
    assert pha_count == 0, f"Expected 0 PHA, got {pha_count}"

def test_neows_closest():
    d = json.load(open(os.path.join(BASE, "data", "neows-2026-12-28.json")))
    neos = d["near_earth_objects"]["2026-12-28"]
    closest = min(neos, key=lambda n: float(n["close_approach_data"][0]["miss_distance"]["kilometers"]))
    assert "2015 XN" in closest["name"], f"Expected 2015 XN as closest, got {closest['name']}"
    miss = float(closest["close_approach_data"][0]["miss_distance"]["kilometers"])
    assert 19000000 < miss < 20000000, f"Closest miss distance out of range: {miss}"

def test_swpc_data_exists():
    path = os.path.join(BASE, "data", "swpc-kp-2026-12-21-28.json")
    assert os.path.exists(path), "SWPC data file missing"
    d = json.load(open(path))
    assert len(d) == 57, f"Expected 57 records, got {len(d)}"
    kps = [r["Kp"] for r in d]
    assert max(kps) == 5.67, f"Expected max Kp 5.67, got {max(kps)}"
    assert min(kps) == 0.33, f"Expected min Kp 0.33, got {min(kps)}"

def test_swpc_latest():
    d = json.load(open(os.path.join(BASE, "data", "swpc-kp-2026-12-21-28.json")))
    latest = d[-1]
    assert latest["time_tag"] == "2026-12-28T00:00:00"
    assert latest["Kp"] == 1.0

def test_marine_data_exists():
    path = os.path.join(BASE, "data", "marine-monaco-2026-12-28.json")
    assert os.path.exists(path), "Marine data file missing"
    d = json.load(open(path))
    h = d["hourly"]
    assert len(h["time"]) == 24, f"Expected 24 hours, got {len(h['time'])}"
    wh = [x for x in h["wave_height"] if x is not None]
    assert max(wh) == 0.54, f"Expected max wave 0.54, got {max(wh)}"
    assert min(wh) == 0.28, f"Expected min wave 0.28, got {min(wh)}"

def test_marine_sst_flat():
    d = json.load(open(os.path.join(BASE, "data", "marine-monaco-2026-12-28.json")))
    sst = [x for x in d["hourly"]["sea_surface_temperature"] if x is not None]
    assert all(s == 15.8 for s in sst), f"SST not flat: {set(sst)}"

def test_observation_files_exist():
    for f in ["obs-01-neows-space.md", "obs-02-swpc-geomagnetic.md", "obs-03-monaco-marine.md"]:
        path = os.path.join(BASE, "observations", f)
        assert os.path.exists(path), f"Missing {f}"

if __name__ == "__main__":
    tests = [v for k, v in globals().items() if k.startswith("test_")]
    passed = 0
    failed = 0
    for t in tests:
        try:
            t()
            passed += 1
            print(f"PASS: {t.__name__}")
        except Exception as e:
            failed += 1
            print(f"FAIL: {t.__name__} — {e}")
    print(f"\n{passed} passed, {failed} failed")
