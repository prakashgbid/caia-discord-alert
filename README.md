# caia-discord-alert

[![CI](https://github.com/prakashgbid/caia-discord-alert/actions/workflows/ci.yml/badge.svg)](https://github.com/prakashgbid/caia-discord-alert/actions/workflows/ci.yml)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](pyproject.toml)

> **Alpha** — API stability not yet guaranteed. External contributions
> welcome after the "Stable v1.0.0" milestone (see [CONTRIBUTING.md](CONTRIBUTING.md)).

Shared Discord webhook alert helper for CAIA services. 3-line send-and-forget
client: never raises, truncates payloads to 1900 chars (Discord's 2000-char
limit with markdown headroom), and resolves the webhook URL from an explicit
argument or the `DISCORD_WEBHOOK_URL` / `DISCORD_WEBHOOK_INFO` environment
variables. Extracted from `caia-scheduler/handlers/_alert.py` and
`caia-hourly-reporter/app/discord_client.py`.

The webhook URL itself is **not** fetched by this library — pass it in from
wherever your service sources secrets (e.g. HashiCorp Vault via
[`caia-vault-client`](https://github.com/prakashgbid/caia-vault-client)) or
via the `DISCORD_WEBHOOK_URL` environment variable.

## Install

```bash
pip install "caia-discord-alert @ git+https://github.com/prakashgbid/caia-discord-alert@v0.1.0"
```

(PyPI trusted publishing is wired in `.github/workflows/release.yml` but not
yet enabled — see [SECURITY.md](SECURITY.md) / repo variables.)

## Quickstart

```python
from caia_discord_alert import send

ok = send(
    "deploy finished",
    webhook="https://discord.com/api/webhooks/...",  # sourced from Vault/secrets manager
)
```

`alert()` is a backward-compatible alias for `send()` used by
`caia-scheduler`.

## Development

```bash
pip install -e ".[dev]"
pytest --cov=caia_discord_alert
```

## License

Apache-2.0 — see [LICENSE](LICENSE).
