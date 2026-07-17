# Overview

The simulation separates network shape from shared protocol concerns:

- `utils.message.Message` defines serialization, checksums, priorities, and TTL handling.
- `star.hub.StarHub` models a central fan-out topology.
- `ring.ring_lead.RingNode` models deterministic hop-by-hop forwarding.
- `gateway.gateway.Gateway` bridges both domains and demonstrates payload encryption.
