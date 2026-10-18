"""
Pytest Fixtures & Test Setup for SnapClass
"""
import os
import sys
from pathlib import Path
import pytest

# Ensure project root is in sys.path
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

# Set test environment flags
os.environ["FLASK_DEBUG"] = "False"
os.environ["SECRET_KEY"] = "test-secret-key-12345"

from backend.app import app


@pytest.fixture(scope="session")
def flask_app():
    """Provides the Flask application instance configured for testing."""
    app.config.update({
        "TESTING": True,
        "DEBUG": False
    })
    yield app


@pytest.fixture(scope="function")
def client(flask_app):
    """Provides a test client for simulating HTTP requests."""
    return flask_app.test_client()
