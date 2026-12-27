import os
import sys
import tempfile

os.environ["DB_PATH"] = os.path.join(tempfile.mkdtemp(), "test.db")
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app import app  # noqa: E402

client = app.test_client()


def test_home_page_opens():
    assert client.get("/").status_code == 200


def test_can_add_an_expense():
    client.post("/add", data={"title": "Coffee", "amount": "120"})
    assert b"Coffee" in client.get("/").data


def test_rejects_a_bad_amount():
    page = client.post(
        "/add", data={"title": "Tea", "amount": "lots"}, follow_redirects=True
    )
    assert b"whole number" in page.data


def test_private_expenses_stay_hidden():
    assert b"Surprise party" not in client.get("/").data


def test_health_check():
    assert client.get("/health").json == {"status": "ok"}
