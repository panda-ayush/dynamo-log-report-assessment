# Fixed Harbor Log Report Task

This repository contains the repaired Terminal-Bench 2 Harbor task from the Project Dynamo assessment. The task asks an agent to summarize an Apache-style access log as `/app/report.json`.

The repaired task uses a digest-pinned image, keeps the oracle and verifier out of the agent environment, declares the correct artifact, and verifies the JSON contract and computed values.

## Validation

Run from this directory:

```bash
harbor run -p . --agent oracle
harbor run -p . --agent nop
```

The oracle scores `1.0`; the no-op agent scores `0.0`.
