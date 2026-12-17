"""Unit tests for redkite_core.utils.config"""

from redkite_core.utils.config import RedkiteConfig, load_config


class TestRedkiteConfig:
    def test_default_values(self):
        config = RedkiteConfig()
        assert config.debug is False

    def test_llm_defaults(self):
        config = RedkiteConfig()
        assert config.llm.proxy_url == "http://localhost:4000"
        assert config.llm.proxy_api_key == "sk-redkite-master"

    def test_env_override(self, monkeypatch):
        monkeypatch.setenv("REDKITE_DEBUG", "true")
        config = RedkiteConfig()
        assert config.debug is True


class TestLoadConfig:
    def test_returns_defaults(self):
        config = load_config()
        assert config.llm.proxy_url == "http://localhost:4000"
