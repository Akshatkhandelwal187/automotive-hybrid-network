"""Gateway that bridges star and ring simulated network domains."""

from __future__ import annotations

from cipher import decrypt, encrypt
from config import NetworkConfig
from ring.ring_lead import RingNode, build_demo_ring
from star.hub import StarHub, StarNode, build_demo_hub
from utils.logger import get_logger
from utils.message import Message

LOGGER = get_logger(__name__)


class Gateway:
    """Route messages between star and ring network segments."""

    def __init__(self, star_hub: StarHub, ring_entry: RingNode, config: NetworkConfig | None = None) -> None:
        self.config = config or NetworkConfig()
        self.gateway_id = self.config.gateway_id
        self.star_hub = star_hub
        self.ring_entry = ring_entry

    def star_to_ring(self, source: StarNode, ring_target: str, payload: str, priority: int = 3) -> Message:
        """Encrypt a star-originated payload and forward it into the ring."""

        encrypted_payload = encrypt(payload, self.config.cipher_key)
        message = Message(source=source.node_id, target=ring_target, payload=encrypted_payload, priority=priority, encrypted=True)
        LOGGER.info("gateway forwarding encrypted star payload from %s to %s", source.node_id, ring_target)
        self.ring_entry.forward(message)
        return message

    def ring_to_star(self, source: RingNode, star_target: str, payload: str, priority: int = 3) -> Message:
        """Encrypt a ring-originated payload and forward it through the star hub."""

        encrypted_payload = encrypt(payload, self.config.cipher_key)
        message = Message(source=source.node_id, target=star_target, payload=encrypted_payload, priority=priority, encrypted=True)
        LOGGER.info("gateway forwarding encrypted ring payload from %s to %s", source.node_id, star_target)
        self.star_hub.route(message)
        return message

    def decode_payload(self, message: Message) -> str:
        """Decode an encrypted gateway payload for diagnostics."""

        if not message.encrypted:
            return message.payload
        return decrypt(message.payload, self.config.cipher_key)


def build_demo_gateway() -> tuple[Gateway, list[StarNode], tuple[RingNode, RingNode, RingNode]]:
    """Create an integrated star-ring gateway demonstration."""

    star_hub, star_nodes = build_demo_hub()
    ring_nodes = build_demo_ring()
    gateway = Gateway(star_hub, ring_nodes[0])
    return gateway, star_nodes, ring_nodes


if __name__ == "__main__":
    demo_gateway, demo_star_nodes, demo_ring_nodes = build_demo_gateway()
    demo_gateway.star_to_ring(demo_star_nodes[0], "RING-NODE-3", "torque-request=120Nm", priority=1)
    demo_gateway.ring_to_star(demo_ring_nodes[2], "STAR-ECU-2", "battery-current=35A", priority=2)
