"""caia-discord-alert: 3-line Discord webhook alert helper.

Extracted from caia-scheduler/handlers/_alert.py + caia-hourly-reporter/app/discord_client.py.
Never raises. Truncates payloads to 1900 chars (Discord's 2000-char limit
with headroom for markdown).
"""
from __future__ import annotations
import logging
import os
from typing import Any

import httpx

log = logging.getLogger("caia_discord_alert")
_MAX = 1900


def send(message: str, webhook: str | None = None, *, timeout: float = 10.0, extras: dict[str, Any] | None = None) -> bool:
    url = webhook or os.environ.get("DISCORD_WEBHOOK_URL") or os.environ.get("DISCORD_WEBHOOK_INFO", "")
    if not url:
        log.warning("no discord webhook configured, dropping alert: %s", message[:120])
        return False
    payload: dict[str, Any] = {"content": message[:_MAX]}
    if extras:
        payload.update(extras)
    try:
        r = httpx.post(url, json=payload, timeout=timeout)
        return r.status_code < 300
    except Exception as exc:
        log.warning("discord alert post failed: %s", exc)
        return False


def alert(*args, **kwargs) -> bool:  # backward-compat alias for scheduler
    return send(*args, **kwargs)


__all__ = ["send", "alert"]
__version__ = "0.1.0"
