"""Shared test helpers.

``require_or_skip(name)`` imports an optional dependency. Locally it skips the
test module when the dependency is absent (so the stdlib-only ledger tests
still run in a bare environment). In CI — ``QUBITLESS_REQUIRE_DEPS=1`` — a
missing dependency is a hard failure, never a silent skip.
"""
import importlib
import os

import pytest


def require_or_skip(name: str):
    try:
        return importlib.import_module(name)
    except ImportError as e:
        if os.environ.get("QUBITLESS_REQUIRE_DEPS") == "1":
            pytest.fail(f"required dependency {name!r} is not installed: {e}")
        pytest.skip(f"{name} not installed", allow_module_level=True)
