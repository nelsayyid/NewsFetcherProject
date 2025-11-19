import db
from app import app as flask_app

def setup_module(module):
    db.init_db()
    db.upsert_posts([
        {"id": 9999, "userId": 1, "title": "test", "body": "body"}
    ])

def test_get_posts():
    client = flask_app.test_client()
    r = client.get('/posts?limit=1')
    assert r.status_code == 200
    data = r.get_json()
    assert isinstance(data, list)
