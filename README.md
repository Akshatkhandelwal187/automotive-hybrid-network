# Automotive Hybrid Network

A lightweight Python simulation of a hybrid automotive communication network.

The project models three common in-vehicle communication patterns:

- **Star topology**: electronic control units (ECUs) send messages through a hub.
- **Ring topology**: nodes forward messages around a deterministic ring.
- **Gateway bridge**: a gateway routes traffic between the star and ring domains.

Messages use a small shared protocol format with checksums, timestamps, priorities, and an educational XOR cipher. The implementation is intentionally dependency-light and can run with the Python standard library.

## Repository layout

```text
automotive-hybrid-network/
├── README.md
├── requirements.txt
├── config.py
├── cipher.py
├── protocol.md
├── star/
├── ring/
├── gateway/
└── utils/
```

## Quick start

Run a star network demonstration:

```bash
python -m star.hub
```

Run a ring network demonstration:

```bash
python -m ring.ring_lead
```

Run the hybrid gateway demonstration:

```bash
python -m gateway.gateway
```

## Development checks

```bash
python -m compileall .
python -m unittest discover
```

## Security note

The XOR cipher is included only to show where confidentiality would fit into the protocol. It is **not** suitable for real automotive or security-sensitive systems.
