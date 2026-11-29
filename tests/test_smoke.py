import sys


def test_python_version():
    assert sys.version_info >= (3, 12)


def test_app_package_is_importable():
    import app  # noqa: F401
