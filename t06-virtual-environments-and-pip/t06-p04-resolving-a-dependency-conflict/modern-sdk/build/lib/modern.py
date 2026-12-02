"""Problem 6.4: Resolving a Dependency Conflict — Modern SDK (Hard).

Problem:
    Provide the ``modern-sdk`` package (version 1.0) that depends on
    ``urllib3>=2`` and works alongside the upgraded ``legacy-sdk`` in a single
    virtual environment.

Approach:
    1. Define simple constants for the SDK name, version, and ``urllib3``
       version specifier.
    2. Implement ``get_version()`` to inspect the installed ``urllib3``
       release via ``importlib.metadata``.
    3. Implement ``fetch_info()`` to return a clear diagnostic dictionary.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

from importlib import metadata

SDK_NAME: str = "modern-sdk"
SDK_VERSION: str = "1.0"
REQUIRED_URLLIB3: str = "urllib3>=2"


def get_version() -> str:
    """Return the installed ``urllib3`` version, or ``'not-installed'``.

    Returns:
        Installed version string of ``urllib3`` if present, else
        ``'not-installed'``.
    """
    try:
        # Read distribution metadata cleanly using the standard library.
        return metadata.version("urllib3")
    except metadata.PackageNotFoundError:
        return "not-installed"


def fetch_info() -> dict[str, str]:
    """Return a summary dictionary describing the ``modern-sdk`` environment.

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
