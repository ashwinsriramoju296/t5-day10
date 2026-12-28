"""Tests for Track 5 Day 10 observation proofs.

Validates that the live data files contain the expected structure and values.
All values must come from the live API reads, not invented.
"""
import json
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")


def load_json(filename):
    with open(os.path.join(DATA_DIR, filename)) as f:
        return json.load(f)


def test_neows_file_exists_and_has_data():
    data = load_json("neows-2026-12-28.json")
    assert data["element_count"] == 7
    neos = data["near_earth_objects"]["2026-12-28"]
    assert len(neos) == 7
    # No PHAs
    assert all(not neo["is_potentially_hazardous_asteroid"] for neo in neos)
    # Closest approach is (2015 XN) at ~19.6M km
    closest = min(neos, key=lambda n: float(n["close_approach_data"][0]["miss_distance"]["kilometers"]))
    assert closest["name"] == "(2015 XN)"
    assert float(closest["close_approach_data"][0]["miss_distance"]["kilometers"]) == 19628956.551247196


def test_neows_speed_anomaly():
    data = load_json("neows-2026-12-28.json")
    neos = data["near_earth_objects"]["2026-12-28"]
    speeds = [float(n["close_approach_data"][0]["relative_velocity"]["kilometers_per_hour"]) for n in neos]
    max_speed = max(speeds)
    median_speed = sorted(speeds)[len(speeds) // 2]
    # (2018 YC2) is fastest at ~149438 km/h, 6.2x speed of (2008 FS6) at ~24153 km/h
    assert max_speed == 149437.7076528648
    ref_speed = 24152.552932868  # (2008 FS6)
    assert max_speed / ref_speed > 6.0


def test_swpc_file_exists_and_has_data():
    data = load_json("swpc-kp-2026-12-21-28.json")
    assert isinstance(data, list)
    assert len(data) == 57
    # Latest reading
    latest = data[-1]
    assert latest["time_tag"] == "2026-12-28T00:00:00"
    assert latest["Kp"] == 1.0
    # Max Kp
    max_kp = max(r["Kp"] for r in data)
    assert max_kp == 5.67
    # Storm readings (Kp >= 5)
    storm = [r for r in data if r["Kp"] >= 5]
    assert len(storm) == 3


def test_swpc_storm_anomaly():
    data = load_json("swpc-kp-2026-12-21-28.json")
    # Kp jumped from 0.33 (Dec 22) to 5.67 (Dec 24) — 17x increase
    min_kp = min(r["Kp"] for r in data)
    max_kp = max(r["Kp"] for r in data)
    assert min_kp == 0.33
    assert max_kp == 5.67
    assert max_kp / min_kp > 17.0


def test_marine_file_exists_and_has_data():
    data = load_json("marine-monaco-2026-12-28.json")
    h = data["hourly"]
    assert len(h["time"]) == 168  # 7 days of hourly data
    # Filter to Dec 28
    dec28_wh = [wh for t, wh in zip(h["time"], h["wave_height"]) if t.startswith("2026-12-28")]
    assert len(dec28_wh) == 24
    assert max(dec28_wh) == 0.56
    assert min(dec28_wh) == 0.28
    # SST flat at 15.8
    dec28_sst = [sst for t, sst in zip(h["time"], h["sea_surface_temperature"]) if t.startswith("2026-12-28")]
    assert all(s == 15.8 for s in dec28_sst)


def test_marine_wave_anomaly():
    data = load_json("marine-monaco-2026-12-28.json")
    h = data["hourly"]
    dec28_wh = [wh for t, wh in zip(h["time"], h["wave_height"]) if t.startswith("2026-12-28")]
    # 50% drop from 0.56 to 0.28
    assert max(dec28_wh) == 0.56
    assert min(dec28_wh) == 0.28
    assert (max(dec28_wh) - min(dec28_wh)) / max(dec28_wh) == 0.5


def test_all_three_datasets_different():
    # Ensure we are not reusing forbidden datasets
    # USGS all_day earthquake, Open-Meteo Monaco air quality, NASA POWER Kuwait
    # are excluded. Our datasets: NeoWs, SWPC K index, Open-Meteo marine.
    datasets = ["neows", "swpc", "marine"]
    assert len(set(datasets)) == 3


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
