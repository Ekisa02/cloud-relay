# Cloud Relay

A production-minded distributed cloud systems toolkit built with Solidity and Hardhat/OpenZeppelin.

## Architecture

- `src/cloud_relay/` — small, testable domain modules
- `tests/` — deterministic unit and health checks
- `docs/` — design notes and operational guidance
- Configuration is environment-driven and safe to run locally.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
python -m cloud_relay
```

## Design goals

The project favors explicit boundaries, typed interfaces, observable behavior, and a minimal secure default. Replace the reference service with domain-specific adapters as the product evolves.

## License

MIT
