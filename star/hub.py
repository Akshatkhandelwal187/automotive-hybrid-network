"""Star topology hub implementation."""

from __future__ import annotations

from config import BROADCAST_TARGET, NetworkConfig
from utils.logger import get_logger
from utils.message import Message

LOGGER = get_logger(__name__)


class StarHub:
    """Central router for star-connected automotive nodes."""

    def __init__(self, hub_id: str = NetworkConfig().star_hub_id) -> None:
        self.hub_id = hub_id
        self.nodes: dict[str, StarNode] = {}

    def register(self, node: "StarNode") -> None:
        """Register a node with the hub."""

        self.nodes[node.node_id] = node
        node.hub = self
        LOGGER.info("registered star node %s", node.node_id)

    def route(self, message: Message) -> None:
        """Route a message to a specific star node or broadcast recipients."""

        if not message.is_valid():
            raise ValueError("invalid star message checksum")
        message.decrement_ttl()
        if message.target == BROADCAST_TARGET:
            for node_id, node in self.nodes.items():
                if node_id != message.source:
                    node.receive(message)
            return
        target = self.nodes.get(message.target)
        if target is None:
            LOGGER.warning("star target %s is not registered", message.target)
            return
        target.receive(message)


class StarNode:
    """Simple ECU-like endpoint connected to a star hub."""

    def __init__(self, node_id: str) -> None:
        self.node_id = node_id
        self.hub: StarHub | None = None
        self.inbox: list[Message] = []

    def send(self, target: str, payload: str, priority: int = 3) -> Message:
        """Create and send a message through the hub."""

        if self.hub is None:
            raise RuntimeError(f"{self.node_id} is not connected to a hub")
        message = Message(source=self.node_id, target=target, payload=payload, priority=priority)
        self.hub.route(message)
        return message

    def receive(self, message: Message) -> None:
        """Store a delivered message."""

        LOGGER.info("%s received message from %s: %s", self.node_id, message.source, message.payload)
        self.inbox.append(message)


def build_demo_hub() -> tuple[StarHub, list[StarNode]]:
    """Create a demo hub and three star nodes."""

    hub = StarHub()
    nodes = [StarNode("STAR-ECU-1"), StarNode("STAR-ECU-2"), StarNode("STAR-ECU-3")]
    for node in nodes:
        hub.register(node)
    return hub, nodes


if __name__ == "__main__":
    _, demo_nodes = build_demo_hub()
    demo_nodes[0].send("STAR-ECU-2", "engine-rpm=2100", priority=2)
    demo_nodes[1].send(BROADCAST_TARGET, "door-lock-state=locked", priority=4)
