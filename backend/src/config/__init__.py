"""
CommunityHub Configuration Module

Usage:
    from backend.src.config import get_settings

    settings = get_settings()

    # Get current providers
    stt_provider = settings.get_stt_provider()      # "local_whisper"
    llm_provider = settings.get_llm_provider()      # "ollama"

    # Get provider configs
    stt_config = settings.get_stt_config()          # {"model": "base", ...}
    llm_config = settings.get_llm_config()          # {"model": "qwen3:8b", ...}

    # Get model ID for LiteLLM
    model_id = settings.get_llm_model_id()          # "ollama/qwen3:8b"

    # Get agent-specific config
    agent_cfg = settings.get_agent_config("chat_agent")
"""

from .settings import Settings, get_settings, reload_settings

__all__ = ["Settings", "get_settings", "reload_settings"]
