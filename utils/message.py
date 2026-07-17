"""Message model and serialization helpers for the network protocol."""

from __future__ import annotations

import hashlib
import json
import time
import uuid
from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass
class Message:
    """Protocol message exchanged between simulated automotive nodes."""

    source: str
    target: str
    payload: str
    priority: int = 3
    ttl: int = 8
    message_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: float = field(default_factory=time.time)
    encrypted: bool = False
    checksum: str = ""

    def __post_init__(self) -> None:
        self.checksum = self.calculate_checksum()

    def calculate_checksum(self) -> str:
        """Calculate a stable checksum over the message content."""

        checksum_data = {
            "source": self.source,
            "target": self.target,
            "payload": self.payload,
            "priority": self.priority,
            "ttl": self.ttl,
            "message_id": self.message_id,
            "timestamp": self.timestamp,
            "encrypted": self.encrypted,
        }
        encoded = json.dumps(checksum_data, sort_keys=True, separators=(",", ":")).encode("utf-8")
        return hashlib.sha256(encoded).hexdigest()

    def is_valid(self) -> bool:
        """Return True when the checksum matches the message body."""

        return self.checksum == self.calculate_checksum()

    def decrement_ttl(self) -> None:
        """Reduce time-to-live before forwarding."""

        if self.ttl <= 0:
            raise ValueError("message ttl already expired")
        self.ttl -= 1
        self.checksum = self.calculate_checksum()

    def to_json(self) -> str:
        """Serialize the message to JSON."""

        return json.dumps(asdict(self), sort_keys=True)

    @classmethod
    def from_json(cls, raw: str) -> "Message":
        """Deserialize and validate a JSON message."""

        data: dict[str, Any] = json.loads(raw)
        checksum = data.pop("checksum")
        message = cls(**data)
        message.checksum = checksum
        if not message.is_valid():
            raise ValueError("message checksum validation failed")
        return message
