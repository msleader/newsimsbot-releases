"""Application version and the release-manifest location used by the update checker."""

from __future__ import annotations

import os

APP_VERSION = "1.2.2"

# HTTPS URL of the release manifest (JSON). Empty = update checks are disabled.
# Manifest shape: {"version": "1.3.0", "url": "https://.../NewSimsBot-v1.3.0-win64.zip",
#                  "sha256": "<64 hex chars of the file at url>", "notes": "..."}
_DEFAULT_UPDATE_MANIFEST_URL = "https://raw.githubusercontent.com/msleader/newsimsbot-releases/main/version.json"


def update_manifest_url() -> str:
    """Manifest URL; `NEWSIMSBOT_UPDATE_URL` overrides the built-in default (useful for testing)."""
    return (os.environ.get("NEWSIMSBOT_UPDATE_URL") or _DEFAULT_UPDATE_MANIFEST_URL).strip()
