"""Demo entry point for the second star node."""

from star.hub import build_demo_hub


if __name__ == "__main__":
    _, nodes = build_demo_hub()
    nodes[1].send("STAR-ECU-3", "node2-temperature=74C")
