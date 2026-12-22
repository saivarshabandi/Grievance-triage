from app import app
from model import classify, find_duplicate

def test_categories():
    assert classify("no power supply in our street")[0] == "Power outage"
    assert classify("live wire fallen on the road")[0] == "Safety"

def test_duplicate():
    assert find_duplicate("my meter is not working", ["my meter is not working"])[0] == 0
    assert find_duplicate("my meter is not working", ["transformer is sparking"]) is None

def test_page():
    r = app.test_client().post("/", data={"complaint": "transformer is sparking"})
    assert r.status_code == 200 and b"Category" in r.data
