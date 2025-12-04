import importlib
import pkgutil
import sys
from packaging import version

# Ensure project package importable
import os
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

expected = {
    "requests": "2.31.0",
    "regex": "2025.11.3",
    "tqdm": "4.66.0",
    "typing_extensions": "4.8.0",
    "pytest": "7.0.0",
    "packaging": "23.0",
}


def get_installed_version(pkg_name):
    try:
        module = importlib.import_module(pkg_name)
        ver = getattr(module, '__version__', None)
        if ver is None:
            # try metadata
            try:
                import importlib.metadata as im
            except Exception:
                import importlib_metadata as im
            try:
                ver = im.version(pkg_name)
            except Exception:
                ver = ''
        return ver
    except Exception:
        return None


def test_packages_import_and_version():
    for pkg, min_ver in expected.items():
        installed = get_installed_version(pkg if pkg != 'PyYAML' else 'yaml')
        assert installed is not None, f"Package {pkg} is not installed"
        assert installed != '', f"Could not determine version for {pkg}"
        assert version.parse(installed) >= version.parse(min_ver), f"{pkg} version {installed} is older than required {min_ver}"
