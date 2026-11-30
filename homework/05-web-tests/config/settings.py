"""Environment configuration shared by page objects and fixtures."""
import os
from dataclasses import dataclass
from urllib.parse import urlparse


@dataclass(frozen=True)
class Settings:
    base_url: str
    action_timeout_ms: int
    navigation_timeout_ms: int
    ajax_timeout_ms: int
    browser_path: str | None

    @classmethod
    def from_env(cls):
        url = os.getenv("BASE_URL", "http://www.uitestingplayground.com").rstrip("/")
        parsed = urlparse(url)
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            raise ValueError("BASE_URL must be an absolute HTTP(S) URL")
        timeouts = [int(os.getenv(key, default)) for key, default in (
            ("ACTION_TIMEOUT_MS", "10000"),
            ("NAVIGATION_TIMEOUT_MS", "30000"),
            ("AJAX_TIMEOUT_MS", "30000"),
        )]
        if any(timeout <= 0 for timeout in timeouts):
            raise ValueError("Timeouts must be positive")
        return cls(url, *timeouts, os.getenv("BROWSER_PATH") or None)
