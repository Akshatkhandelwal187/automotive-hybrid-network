"""Demo entry point for the third star node."""

from config import BROADCAST_TARGET
from star.hub import build_demo_hub


if __name__ == "__main__":
    _, nodes = build_demo_hub()
    nodes[2].send(BROADCAST_TARGET, "node3-diagnostic=ready")
