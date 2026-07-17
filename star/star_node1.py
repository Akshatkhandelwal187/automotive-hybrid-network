"""Demo entry point for the first star node."""

from star.hub import build_demo_hub


if __name__ == "__main__":
    _, nodes = build_demo_hub()
    nodes[0].send("STAR-ECU-2", "node1-health=ok")
