import os


def test_production_config_disables_db_listing():
    with open("config/production.conf", "r", encoding="utf-8") as f:
        content = f.read()
    assert "list_db = False" in content
    assert "proxy_mode = True" in content
