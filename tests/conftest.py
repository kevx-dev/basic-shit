"""
Pytest configuration for basic-shit tests.
"""

import pytest


@pytest.fixture
def mock_project(tmp_path):
    """Create a mock project structure for testing."""
    # Root markers
    (tmp_path / ".project_root").touch()
    (tmp_path / "README.md").touch()

    # Source code
    src = tmp_path / "src"
    src.mkdir()

    # Data directory
    data = tmp_path / "data"
    data.mkdir()

    return tmp_path
