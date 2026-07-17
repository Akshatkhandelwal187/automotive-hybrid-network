"""Demo entry point for the third ring node."""

from ring.ring_lead import build_demo_ring


if __name__ == "__main__":
    _, _, node3 = build_demo_ring()
    node3.send("RING-NODE-2", "regen-brake=requested")
