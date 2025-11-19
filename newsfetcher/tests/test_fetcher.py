from fetcher import fetch_posts

def test_fetch_posts():
    posts = fetch_posts()
    assert isinstance(posts, list)
    assert len(posts) > 0

    first = posts[0]
    assert "title" in first
    assert "body" in first