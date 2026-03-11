"""
CommunityHub Configuration Loader

Loads settings from:
1. .env file (secrets, API keys)
2. config.yaml (application settings)
3. config.local.yaml (local overrides, optional)

Usage:
    from backend.src.config import get_settings

    settings = get_settings()
    stt_provider = settings.get_stt_provider()
    llm_config = settings.get_llm_config()
"""

import os
import re
from pathlib import Path
from typing import Any, Optional

import yaml
from pydantic import Field
from pydantic_settings import BaseSettings


def deep_merge(base: dict, override: dict) -> dict:
    """Deep merge two dictionaries. Override values take precedence."""
    result = base.copy()
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def resolve_env_vars(config: Any) -> Any:
    """Recursively resolve ${VAR} patterns in config values."""
    if isinstance(config, dict):
        return {k: resolve_env_vars(v) for k, v in config.items()}
    elif isinstance(config, list):
        return [resolve_env_vars(item) for item in config]
    elif isinstance(config, str):
        # Match ${VAR_NAME} pattern
        pattern = r'\$\{([^}]+)\}'
        matches = re.findall(pattern, config)
        result = config
        for var_name in matches:
            env_value = os.getenv(var_name, "")
            result = result.replace(f"${{{var_name}}}", env_value)
        return result
    return config


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.

    Secrets and sensitive values come from .env file.
    Application configuration comes from config.yaml.
    """

    # API Keys (from .env)
    groq_api_key: Optional[str] = Field(default=None, alias="GROQ_API_KEY")
    openai_api_key: Optional[str] = Field(default=None, alias="OPENAI_API_KEY")
    qdrant_api_key: Optional[str] = Field(default=None, alias="QDRANT_API_KEY")

    # URLs (from .env)
    ollama_base_url: str = Field(default="http://localhost:11434", alias="OLLAMA_BASE_URL")
    qdrant_url: str = Field(default="http://localhost:6333", alias="QDRANT_URL")

    # Paths (from .env)
    database_path: str = Field(default="./data/community_hub.db", alias="DATABASE_PATH")

    # Environment
    environment: str = Field(default="development", alias="ENVIRONMENT")
    debug: bool = Field(default=True, alias="DEBUG")

    # Loaded from config.yaml (populated after init)
    _config: dict = {}

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        populate_by_name = True
        extra = "ignore"

    def model_post_init(self, __context: Any) -> None:
        """Load config.yaml after environment variables are loaded."""
        self._load_config()

    def _load_config(self) -> None:
        """Load configuration from yaml files."""
        # Find project root (where config.yaml lives)
        current = Path.cwd()
        config_path = current / "config.yaml"

        # Try to find config.yaml in parent directories
        for _ in range(5):  # Max 5 levels up
            if config_path.exists():
                break
            current = current.parent
            config_path = current / "config.yaml"

        if config_path.exists():
            with open(config_path) as f:
                self._config = yaml.safe_load(f) or {}

            # Apply local overrides if exists
            local_config_path = config_path.parent / "config.local.yaml"
            if local_config_path.exists():
                with open(local_config_path) as f:
                    local_config = yaml.safe_load(f) or {}
                    self._config = deep_merge(self._config, local_config)

            # Resolve environment variables in config
            self._config = resolve_env_vars(self._config)

    @property
    def config(self) -> dict:
        """Get the full configuration dictionary."""
        return self._config

    # -----------------------------------------
    # STT (Speech-to-Text) Configuration
    # -----------------------------------------

    def get_stt_provider(self) -> str:
        """Get configured STT provider name."""
        return self._config.get("stt", {}).get("provider", "local_whisper")

    def get_stt_config(self, provider: Optional[str] = None) -> dict:
        """Get configuration for a specific STT provider."""
        provider = provider or self.get_stt_provider()
        providers = self._config.get("stt", {}).get("providers", {})
        return providers.get(provider, {})

    # -----------------------------------------
    # LLM Configuration
    # -----------------------------------------

    def get_llm_provider(self) -> str:
        """Get configured LLM provider name."""
        return self._config.get("llm", {}).get("provider", "ollama")

    def get_llm_config(self, provider: Optional[str] = None) -> dict:
        """Get configuration for a specific LLM provider."""
        provider = provider or self.get_llm_provider()
        providers = self._config.get("llm", {}).get("providers", {})
        config = providers.get(provider, {})

        # Add API key based on provider
        if provider == "groq" and self.groq_api_key:
            config["api_key"] = self.groq_api_key
        elif provider == "openai" and self.openai_api_key:
            config["api_key"] = self.openai_api_key

        return config

    def get_llm_model_id(self, provider: Optional[str] = None) -> str:
        """Get the full model ID for LiteLLM (e.g., 'ollama/qwen3:8b')."""
        provider = provider or self.get_llm_provider()
        config = self.get_llm_config(provider)
        model = config.get("model", "qwen3:8b")

        if provider == "ollama":
            return f"ollama/{model}"
        elif provider == "groq":
            return f"groq/{model}"
        elif provider == "openai":
            return model  # OpenAI models don't need prefix
        return model

    # -----------------------------------------
    # Embeddings Configuration
    # -----------------------------------------

    def get_embeddings_provider(self) -> str:
        """Get configured embeddings provider name."""
        return self._config.get("embeddings", {}).get("provider", "local")

    def get_embeddings_config(self, provider: Optional[str] = None) -> dict:
        """Get configuration for a specific embeddings provider."""
        provider = provider or self.get_embeddings_provider()
        providers = self._config.get("embeddings", {}).get("providers", {})
        config = providers.get(provider, {})

        if provider == "openai" and self.openai_api_key:
            config["api_key"] = self.openai_api_key

        return config

    # -----------------------------------------
    # Vector Store Configuration
    # -----------------------------------------

    def get_vector_store_config(self) -> dict:
        """Get vector store configuration."""
        config = self._config.get("vector_store", {}).get("qdrant", {})
        config["url"] = self.qdrant_url
        if self.qdrant_api_key:
            config["api_key"] = self.qdrant_api_key
        return config

    # -----------------------------------------
    # Agent Configuration
    # -----------------------------------------

    def get_agent_config(self, agent_name: str) -> dict:
        """Get configuration for a specific agent."""
        agents_config = self._config.get("agents", {})
        agent_config = agents_config.get(agent_name, {})

        # If agent has custom LLM provider, resolve it
        llm_provider = agent_config.get("llm_provider")
        if llm_provider:
            agent_config["llm_model_id"] = self.get_llm_model_id(llm_provider)
            agent_config["llm_config"] = self.get_llm_config(llm_provider)
        else:
            # Use default
            agent_config["llm_model_id"] = self.get_llm_model_id()
            agent_config["llm_config"] = self.get_llm_config()

        return agent_config

    # -----------------------------------------
    # API Configuration
    # -----------------------------------------

    def get_api_config(self) -> dict:
        """Get API server configuration."""
        return self._config.get("api", {
            "host": "0.0.0.0",
            "port": 8000,
            "cors_origins": ["http://localhost:3000"]
        })

    # -----------------------------------------
    # Database Configuration
    # -----------------------------------------

    def get_database_path(self) -> Path:
        """Get resolved database path."""
        return Path(self.database_path)


# -----------------------------------------
# Global Singleton
# -----------------------------------------

_settings: Optional[Settings] = None


def get_settings() -> Settings:
    """Get the global settings instance (singleton)."""
    global _settings
    if _settings is None:
        _settings = Settings()
    return _settings


def reload_settings() -> Settings:
    """Force reload settings (useful for testing)."""
    global _settings
    _settings = Settings()
    return _settings
