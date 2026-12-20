# Security Policy

## Reporting a Vulnerability

**Please do not report security vulnerabilities through public GitHub issues.**

Report them privately using GitHub's
[Report a vulnerability](https://docs.github.com/en/code-security/security-advisories/privately-reporting-a-security-vulnerability)
feature: open the **Security** tab of this repository and click
*“Report a vulnerability.”* This creates a private draft security advisory
visible only to the maintainer.

Please include:

- A description of the vulnerability and its impact.
- Steps to reproduce, ideally with a minimal proof of concept.
- The affected component, version, and commit SHA (if known).
- Any suggested remediation.

## Scope

**In scope**

- RouteFoundry application code in this repository (backend, frontend,
  outbox worker, `mock_erp`, and data tooling).
- CI/CD and supply-chain configuration (workflows, dependency management).

**Out of scope**

- Third-party services and data sources (IMF PortWatch, NGA World Port Index,
  Open Supply Hub, Kpler). Report those to their respective maintainers.
- Vulnerabilities in upstream dependencies. Please report them upstream; this
  repo tracks them with Dependabot and `pip-audit`.

## Supported Versions

| Version | Supported |
| ------- | --------- |
| `main`  | ✅        |

This is a portfolio project with no released versions or LTS branches. Security
fixes land on `main`.

## Response

We aim to acknowledge reports within a few business days and will coordinate a
fix and disclosure timeline with the reporter. Reporters are credited unless
they prefer to remain anonymous.

## Security Controls in This Repository

- **Secret scanning:** `detect-secrets` in pre-commit and `gitleaks` in CI,
  plus GitHub secret scanning / push protection.
- **Least-privilege CI:** workflows default to `permissions: contents: read`.
- **Pinned actions:** every third-party (and first-party) action is pinned to a
  full 40-character commit SHA — never a mutable tag.
- **Supply chain:** committed lockfiles, Dependabot version updates with a
  7-day cooldown, and `pip-audit` in CI.
- **Append-only audit trail:** the design uses a hash-chained audit log with
  `TRUNCATE`/mutation guards (see the build plan).