# hermes-3d-control

A community-safe, local-first control bridge for experimenting with Hermes Agent integrations around 3D-printer workflows.

## Safety posture

- **Read-only by default:** v0.1 scaffolding is intended for observation, metadata, and future planning only.
- **Safety-gated mutations:** any future operation that could change printer state must be explicitly gated, validated, and auditable.
- **No direct physical action in v0.1:** this project does not send movement, heating, extrusion, print-start, or other physical-control commands.
- **Local-only defaults:** defaults should avoid network exposure and should not call external services unless a user explicitly configures that behavior.
- **Separate from Shamu:** this is a clean public-ready project and is not a clone, fork, or modification of `breakingcircuits1337/ShaMu`.
- **Creality K1 SE target:** Creality/K1 SE support should start as read-only discovery/status/temperature/job metadata before any hardware-control feature is considered.
- **No private Hermes profile files:** do not include user-specific Hermes profile data, secrets, tokens, printer credentials, or local machine configuration.

## Development

Requires Python 3.10+.

```bash
python -m pytest
```

The package import name is `hermes_3dp_bridge`.
