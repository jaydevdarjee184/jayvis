class LLMProviderError(Exception):
    """Base exception for language model provider failures."""


class ProviderConfigurationError(LLMProviderError):
    """Raised when a provider is selected but not configured correctly."""


class ProviderExecutionError(LLMProviderError):
    """Raised when a provider cannot complete a generation request."""
