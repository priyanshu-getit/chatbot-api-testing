import requests
import pytest
import json

BASE_URL = "https://api.chucknorris.io/jokes/random"

def test_status_code():
    res = requests.get(BASE_URL)
    assert res.status_code == 200, f"Expected 200, got {res.status_code}"

def test_speed():
    res = requests.get(BASE_URL)
    assert res.elapsed.total_seconds() < 2, "Response delay too long"

def test_json_body():
    res = requests.get(BASE_URL)
    data = res.json()
    assert "value" in data, "Missing 'value' in JSON"
    assert data["value"].strip() != "", "Response text empty"
