# License audit before MIT release

Audit date: 2026-12-29.

This repository is currently marked `Proprietary` in `pyproject.toml` and has no
`LICENSE` file. The owner asked to add the MIT license (`Copyright (c) 2026 Andrei
Gomonov`) so the project can qualify for open-source grants.

**MIT was not added.** Two in-tree items block a blanket MIT grant: vendored
AWS WAF solver code with no verified license, and a GPL-2.0-only C launcher.
Python package dependencies are compatible with MIT at a high level.

This note records the findings and the options. It is not legal advice.

## Blockers

### 1. Vendored AWS WAF solver — license unclear / unlicensed

Path: `app/crawlers/adapters/rabota_md/waf/`

Files derived from upstream:

- `solver.py`
- `crypto.py`
- `signals.py` (upstream `signal.py`)
- `metrics.py`
- `webgl.json`

Provenance is recorded in `app/crawlers/adapters/rabota_md/waf/UPSTREAM.md`:

- Repository: https://github.com/Switch3301/Aws-Waf-Solver
- Pinned commit: `fed489c54fe2eb10a6dfac5b4d4c5dfcb06b8808`

Independent check on 2026-12-29:

- GitHub reports `license: null` for `Switch3301/Aws-Waf-Solver`.
- The pinned tree and current `main` contain no `LICENSE` or `NOTICE` file.
- The upstream README shows an MIT badge that links to `LICENSE`, but that file
  returns 404.
- The same README ends with “for educational and research purposes”.

A badge is not a license grant. Without a copyright notice and license text,
the default is all rights reserved. This repository cannot relicense those
files under MIT, and cannot honestly describe the combined work as MIT-only.

`http_client.py`, `token_provider.py`, `watchdog.py`, `errors.py`, and
`__init__.py` look like JobHunter integration code, not verbatim upstream files.

Options:

1. Obtain a written license from the upstream copyright holder that permits
   redistribution under MIT (or another MIT-compatible license), then keep
   attribution in `NOTICE`.
2. Replace the vendored solver with an independent implementation, or drop the
   pure-Python WAF path and keep only separately licensed browser transport.
3. Remove the vendored files from the public tree until a license is confirmed.

Until one of those happens, do not add a repository-wide MIT `LICENSE`.

### 2. GPL-2.0-only A51 launcher — cannot be relicensed as MIT as-is

Path: `deploy/a51-native-launcher.c`

The file header is `SPDX-License-Identifier: GPL-2.0-only` and states that it is
derived from `SeniorStackOverflow/a51-kvm` `probes/docker/launcher.c` at commit
`ac9f151387808a836b684972e3a3af323641110b`. Upstream `a51-kvm` is GPL-2.0.

GPL-2.0 code can be distributed, but it cannot be placed under MIT. A root
`LICENSE` that says the whole repository is MIT would mis-state this file.

The launcher is a separate C program used only for Samsung A51 DEV Docker
startup. It is not linked into the Python application. That supports treating
it as an aggregated work, with its own GPL-2.0 terms, rather than forcing the
Python application to become GPL. Aggregation still requires keeping the GPL
notices and providing the GPL license text if the file is distributed.

The `a51-kvm` Git history is authored by Andrei Gomonov / SeniorStackOverflow.
If that person is the sole copyright holder, they can relicense this derived
file. Until that happens, the file stays GPL-2.0-only.

Options:

1. If Andrei Gomonov is the sole copyright holder of the launcher and of
   `a51-kvm`, explicitly relicense `deploy/a51-native-launcher.c` under MIT and
   update the SPDX header.
2. Keep the file GPL-2.0-only, add `LICENSE.GPL-2.0`, and license only the
   original JobHunter code under MIT after the WAF blocker is resolved.
3. Remove the launcher from this repository and keep it in the GPL `a51-kvm`
   tree.

## Other third-party material

### HTML test fixtures

`tests/fixtures/rabota_md/` is mostly synthetic markup with example employers
and `example.test` contacts.

`tests/fixtures/delucru_md/` includes reduced pages that still carry real-looking
employer names, job IDs, phone numbers, and personal or role mailboxes, for
example:

- `job_88409_it.html` — FXBITS, `radu.cibotaru@fxbits.io`
- `job_43867_retail.html` — Profmet Grup, `recrutare@profmet.md`
- `job_55318_horeca.html` — Casa della pizza contacts
- `job_top_angajator_14733.html` — Supermarket Nr1, a named mailbox, and a phone
  number

Those fixtures are adapter test data, not a licensed dataset. Redistributing
scraped vacancy pages and personal contact details is a separate copyright and
privacy issue from the MIT grant. Before a public open-source release, replace
them with synthetic fixtures and update the tests that assert the current
values (`tests/unit/test_delucru_adapter.py`).

### Assets and original UI

- `app/admin/static/favicon.svg`, `admin.js`, and `panel.css` appear original.
- Admin templates use inline SVG icons; no vendored CSS/JS framework is present.
- `deploy/socks5d/` is original Go with a local `go.mod` and no third-party Go
  modules.
- `fixture_site/` uses invented employers and `*.example` contacts.

### Runtime images, not vendored source

Compose and CI pull `postgres:16-alpine`, `redis:7-alpine`, and
`caddy:2.10-alpine`. Those images are not copied into this repository.

`redis:7-alpine` currently tracks Redis 7.4, which is RSALv2/SSPLv1 rather than
BSD. That does not change the license of this source tree, because Redis is not
distributed here. A grant review that wants an OSI-only runtime can pin
`redis:7.2-alpine` (BSD-3-Clause) or use Valkey.

PostgreSQL uses the PostgreSQL License. Caddy is Apache-2.0. The application
image is based on `python:3.12-slim-bookworm`.

## Python dependencies

Direct dependencies in `pyproject.toml` and the locked transitive set were
checked from PyPI metadata. Observed licenses are permissive or weak
file-level copyleft:

- MIT, BSD, Apache-2.0, ISC, PSF/PSFL, Unlicense, MIT-0
- MPL-2.0 for `certifi` and `pathspec`; `tqdm` is MPL-2.0 AND MIT

No GPL, LGPL, or AGPL Python package was found in that scan. MPL-2.0
dependencies do not require this project to be MPL, provided those packages
themselves are not modified and redistributed under different terms.

Optional `playwright` is Apache-2.0. Optional `playwright-stealth` is MIT.

`cryptography` is Apache-2.0 OR BSD-3-Clause. Google API client libraries are
Apache-2.0.

Using these packages as dependencies is compatible with releasing original
JobHunter code under MIT. If binary wheels or a container image are
distributed, retain the upstream license notices those packages require.

## What a later MIT change still needs

After the WAF solver is licensed, replaced, or removed, and the GPL launcher is
relicensed, split out, or kept under GPL-2.0:

1. Add `LICENSE` with the MIT text and `Copyright (c) 2026 Andrei Gomonov`.
2. Change `pyproject.toml` from `Proprietary` to MIT.
3. Mention the license in `README.md`.
4. Add `NOTICE` entries for any remaining third-party code that requires
   attribution, including the WAF solver if a compatible license is obtained,
   and the GPL launcher if it remains in the tree.
5. Sanitize Delucru fixtures that contain real contact data.
