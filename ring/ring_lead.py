"""Ring topology implementation and demo lead node."""

from __future__ import annotations

from utils.logger import get_logger
from utils.message import Message

LOGGER = get_logger(__name__)


class RingNode:
    """Node that forwards messages to the next node in a ring."""

    def __init__(self, node_id: str) -> None:
        self.node_id = node_id
        self.next_node: RingNode | None = None
        self.inbox: list[Message] = []

    def connect_next(self, node: "RingNode") -> None:
        """Connect this node to the next ring member."""

        self.next_node = node

    def send(self, target: str, payload: str, priority: int = 3) -> Message:
        """Send a message into the ring."""

        message = Message(source=self.node_id, target=target, payload=payload, priority=priority)
        self.forward(message)
        return message

    def forward(self, message: Message) -> None:
        """Deliver or forward a message according to its target and TTL."""

        if not message.is_valid():
            raise ValueError("invalid ring message checksum")
        if message.target == self.node_id:
            LOGGER.info("%s received message from %s: %s", self.node_id, message.source, message.payload)
            self.inbox.append(message)
            return
        if self.next_node is None:
            raise RuntimeError(f"{self.node_id} is not connected to a next ring node")
        message.decrement_ttl()
        self.next_node.forward(message)


def build_demo_ring() -> tuple[RingNode, RingNode, RingNode]:
    """Create a three-node ring."""

    lead = RingNode("RING-LEAD")
    node2 = RingNode("RING-NODE-2")
    node3 = RingNode("RING-NODE-3")
    lead.connect_next(node2)
    node2.connect_next(node3)
    node3.connect_next(lead)
    return lead, node2, node3


if __name__ == "__main__":
    ring_lead, _, _ = build_demo_ring()
    ring_lead.send("RING-NODE-3", "battery-soc=82", priority=1)
