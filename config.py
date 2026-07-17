"""Shared configuration for the automotive hybrid network simulation."""

from __future__ import annotations

from dataclasses import dataclass


DEFAULT_CIPHER_KEY = "hybrid-demo-key"
DEFAULT_TTL = 8
BROADCAST_TARGET = "broadcast"


@dataclass(frozen=True)
class NetworkConfig:
    """Runtime settings used by topology demos."""

    cipher_key: str = DEFAULT_CIPHER_KEY
    default_ttl: int = DEFAULT_TTL
    star_hub_id: str = "STAR-HUB"
    ring_lead_id: str = "RING-LEAD"
    gateway_id: str = "GATEWAY-1"
