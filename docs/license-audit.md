# License audit before MIT release

Audit date: 2026-12-29. Blockers resolved on the same day.

JobHunter is released under the MIT License (`LICENSE`, copyright 2026 Andrei
Gomonov). The earlier blockers were resolved as follows.

## Resolved blockers

### Vendored AWS WAF solver

Upstream: https://github.com/Switch3301/Aws-Waf-Solver at
`fed489c54fe2eb10a6dfac5b4d4c5dfcb06b8808`. Rechecked: GitHub license metadata
is still `null`, and the tree still has no `LICENSE` file. The vendored
`solver.py`, `crypto.py`, `signals.py`, `metrics.py`, and `webgl.json` were
removed. A compatibility stub remains so Rabota.md can skip pure-Python
challenge solving with a warning instead of crashing.

### GPL-2.0 A51 launcher

`deploy/a51-native-launcher.c` was removed from this MIT tree. A51 DEV setup
now builds the launcher from
https://github.com/SeniorStackOverflow/a51-kvm (`probes/docker/launcher.c`)
or from `JOBHUNTER_A51_LAUNCHER_SOURCE`.

### Delucru fixtures

Personal or real-looking employer contact emails and phone numbers in
`tests/fixtures/delucru_md/` were replaced with `example.test` addresses and
obviously fake `+373 60 000 xxx` numbers.

## Dependencies

Python dependencies remain permissive or weak file-level copyleft (MIT, BSD,
Apache-2.0, ISC, PSF, MPL-2.0). No GPL/AGPL Python package was found in the
earlier scan. Runtime images such as Redis are not vendored in this repository.
