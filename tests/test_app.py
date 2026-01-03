from live_attack_map import create_app


def test_index():
    app = create_app()
    client = app.test_client()
    response = client.get('/')
    assert response.status_code == 200
    assert b'Live Attack Map' in response.data
