"""Smoke test proving the CI toolchain (uv + pytest) is wired end-to-end.

Intentionally trivial and contains NO RouteFoundry domain logic. It exists so
the hardened CI pipeline has a real, passing test from the first PR. Step 1 of
the build plan replaces/augments this with real application tests.
"""

from __future__ import annotations

import sys


def test_toolchain_smoke() -> None:
    """The interpreter and test runner are wired correctly."""
    assert sys.version_info >= (3, 12)
