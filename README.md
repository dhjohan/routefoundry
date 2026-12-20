# routefoundry

Supply-chain ontology command center: 1-hop rerouting simulator,
deadlock-free transactional write-backs, hash-chained audit log, and
lease-backed outbox (FastAPI + PostgreSQL + React).

> **Status:** under active construction. This repository is being built
> step-by-step from a staged master plan. See [`AGENTS.md`](AGENTS.md) for the
> canonical contribution, verification, and automation rules.

## Data Sources & Attribution

RouteFoundry ingests and re-serves public maritime / supply-chain data. Per the
upstream terms, attribution is required:

**Sources: Kpler; UN Global Platform; IMF PortWatch.**

Additional sources: NGA World Port Index (Pub 150) and Open Supply Hub facility
records. These data sources are used for **non-commercial portfolio purposes**
and remain the property of their respective owners. The code is licensed under
MIT (see [`LICENSE`](LICENSE)); data licensing is governed by the upstream
providers, not by this repository's code license.

## License

Code is released under the **MIT License** — see [`LICENSE`](LICENSE).

## Security

Please report vulnerabilities **privately** — see [`SECURITY.md`](SECURITY.md).
Do **not** open public issues for security exploits.

## Contributing / Agents

Read [`AGENTS.md`](AGENTS.md) first. It is the single source of truth for
setup, verification commands, module boundaries, hard prohibitions, and the
definition of done. Pull requests follow
[`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md).