"""Demo entry point for the second ring node."""

from ring.ring_lead import build_demo_ring


if __name__ == "__main__":
    _, node2, _ = build_demo_ring()
    node2.send("RING-LEAD", "inverter-temp=48C")
