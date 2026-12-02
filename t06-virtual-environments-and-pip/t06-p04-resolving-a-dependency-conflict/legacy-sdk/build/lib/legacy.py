"""Problem 6.4: Resolving a Dependency Conflict — Legacy SDK (Hard).

Problem:
    Two local packages (``legacy-sdk`` and ``modern-sdk``) previously
    conflicted on ``urllib3`` versions (``urllib3<2`` vs ``urllib3>=2``).
    Upgrading ``legacy-sdk`` to version 1.1 with ``urllib3>=2`` resolves the
    conflict cleanly so both SDKs coexist in one virtual environment.

Approach:
    1. Define simple constants describing the SDK name, version, and
       ``urllib3`` requirement.
    2. Implement ``get_version()`` to return the installed ``urllib3``
       version using ``importlib.metadata``.
    3. Implement ``fetch_info()`` to return a clean status dictionary.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

from importlib import metadata

SDK_NAME: str = "legacy-sdk"
SDK_VERSION: str = "1.1"
REQUIRED_URLLIB3: str = "urllib3>=2"


def get_version() -> str:
    """Return the installed ``urllib3`` version, or ``'not-installed'``.

    Returns:
        Installed version string of ``urllib3`` if present, else
        ``'not-installed'``.
    """
    try:
        # Query package metadata directly without relying on urllib3 internals.
        return metadata.version("urllib3")
    except metadata.PackageNotFoundError:
        return "not-installed"


def fetch_info() -> dict[str, str]:
    """Return a summary dictionary describing the ``legacy-sdk`` environment.

    Returns:
        Dictionary containing SDK name, version, requirement, and detected
        ``urllib3`` version.
    """
    return {
        "sdk": SDK_NAME,
        "version": SDK_VERSION,
        "requirement": REQUIRED_URLLIB3,
        "urllib3_version": get_version(),
    }


if __name__ == "__main__":
    # Print a quick compatibility summary when run directly.
    info = fetch_info()
    print(f"{info['sdk']} v{info['version']} (requires {info['requirement']})")
    print(f"Installed urllib3: {info['urllib3_version']}")
