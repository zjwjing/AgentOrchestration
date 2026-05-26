import pytest
from src.common.config import Config

class TestConfig:
    def test_load_config(self, tmp_path):
        config_file = tmp_path / "config.json"
        config_file.write_text('{"app": {"name": "test", "port": 8080}}')
        config = Config(str(config_file))
        assert config.get("app.name") == "test"
        assert config.get("app.port") == 8080

    def test_default_value(self):
        config = Config()
        assert config.get("nonexistent.key", "default") == "default"

    def test_set_value(self):
        config = Config()
        config.set("database.host", "localhost")
        assert config.get("database.host") == "localhost"

    def test_nested_set(self):
        config = Config()
        config.set("a.b.c.d", "value")
        assert config.get("a.b.c.d") == "value"

    def test_to_dict(self):
        config = Config()
        config.set("key1", "value1")
        config.set("key2", "value2")
        data = config.to_dict()
        assert data["key1"] == "value1"
        assert data["key2"] == "value2"

    def test_reject_empty_key_get(self):
        config = Config()
        with pytest.raises(ValueError):
            config.get("a..b")

    def test_reject_leading_dot_get(self):
        config = Config()
        with pytest.raises(ValueError):
            config.get(".a")

    def test_reject_trailing_dot_get(self):
        config = Config()
        with pytest.raises(ValueError):
            config.get("a.")

    def test_reject_empty_key_set(self):
        config = Config()
        with pytest.raises(ValueError):
            config.set("a..b", "v")

    def test_reject_leading_dot_set(self):
        config = Config()
        with pytest.raises(ValueError):
            config.set(".a", "v")

    def test_reject_trailing_dot_set(self):
        config = Config()
        with pytest.raises(ValueError):
            config.set("a.", "v")

    def test_valid_keys_still_work(self):
        config = Config()
        config.set("a.b.c", "v")
        assert config.get("a.b.c") == "v"
