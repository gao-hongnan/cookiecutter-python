"""Placeholder tests demonstrating the test infrastructure."""

from importlib.metadata import version

import pytest
from pytest_mock import MockFixture


def test_import_package() -> None:
    """Verify the package exposes the installed distribution version."""
    from {{ cookiecutter.package_name }} import __version__

    assert __version__ == version("{{ cookiecutter.project_slug }}")


def test_with_fixture(sample_fixture: dict[str, str]) -> None:
    """Demonstrate using a fixture from conftest.py.

    Parameters
    ----------
    sample_fixture : dict[str, str]
        Fixture from conftest.py.
    """
    assert sample_fixture["key"] == "value"


@pytest.mark.unit
def test_unit_marker() -> None:
    """Demonstrate using the @pytest.mark.unit marker."""
    assert True


@pytest.mark.asyncio
async def test_async_example() -> None:
    """Demonstrate async testing with pytest-asyncio."""
    result = await async_add(1, 2)
    assert result == 3


async def async_add(a: int, b: int) -> int:
    """Simple async function for testing.

    Parameters
    ----------
    a : int
        First number.
    b : int
        Second number.

    Returns
    -------
    int
        Sum of a and b.
    """
    return a + b


def test_with_mock(mocker: MockFixture) -> None:
    """Demonstrate using pytest-mock.

    Parameters
    ----------
    mocker : MockFixture
        Pytest-mock fixture.
    """
    mock_func = mocker.Mock(return_value=42)
    assert mock_func() == 42
    mock_func.assert_called_once()


@pytest.mark.parametrize(("value", "expected"), [(1, 1), (2, 4), (3, 9)])
def test_parametrized(value: int, expected: int) -> None:
    """Demonstrate parametrized tests.

    Parameters
    ----------
    value : int
        Input value.
    expected : int
        Expected output.
    """
    assert value * value == expected
