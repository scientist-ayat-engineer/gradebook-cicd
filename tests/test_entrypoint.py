import app as entrypoint


def test_vercel_entrypoint_exposes_the_fastapi_app():
    paths = {route.path for route in entrypoint.app.routes}
    assert "/api/grade" in paths
    assert "/api/class" in paths
    assert "/" in paths
