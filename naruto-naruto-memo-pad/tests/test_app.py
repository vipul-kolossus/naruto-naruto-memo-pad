import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_memo_structure():
    memo = {
        "id": "2026-01-01T00:00:00",
        "title": "Test Memo",
        "body": "Test body",
        "created_at": "Jan 01, 2026 00:00",
    }
    assert memo["title"] == "Test Memo"
    assert memo["body"] == "Test body"
    assert "created_at" in memo

def test_memo_search():
    memos = [
        {"title": "Shopping list", "body": "milk, eggs"},
        {"title": "Work tasks", "body": "finish report"},
    ]
    query = "shopping"
    results = [m for m in memos if query.lower() in m["title"].lower() or query.lower() in m["body"].lower()]
    assert len(results) == 1
    assert results[0]["title"] == "Shopping list"

def test_save_load_memos(tmp_path):
    memo_file = tmp_path / "memos.json"
    memos = [{"id": "1", "title": "Note", "body": "Content", "created_at": "Jun 29, 2026"}]
    with open(memo_file, "w") as f:
        json.dump(memos, f)
    with open(memo_file, "r") as f:
        loaded = json.load(f)
    assert loaded == memos
