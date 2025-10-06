# tests/test_function_app.py
import azure.functions as func
from cicd5.function_app import http_helo  # ← σωστό import για v2 model

def test_http_helo():
    req = func.HttpRequest(
        method="GET",
        url="http://localhost/api/http_helo",
        params={"name": "Pytest"},
        headers={},
        route_params={},
        body=None,
    )
    resp = http_helo(req)
    assert resp.status_code == 200
    assert b"Hello, Pytest" in resp.get_body()
