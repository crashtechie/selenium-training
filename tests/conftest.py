"""
Pytest configuration and fixtures for Selenium tests.
"""
import os
import pytest
from dotenv import load_dotenv

# Load environment variables at the start of test session
load_dotenv()


@pytest.fixture(scope="session")
def base_url():
    """Fixture to provide base URL from environment."""
    return os.getenv("BASE_URL", "http://localhost:8000")


@pytest.fixture(scope="session")
def admin_credentials():
    """Fixture to provide admin credentials from environment."""
    return {
        "username": os.getenv("ADMIN_USERNAME", "admin01"),
        "password": os.getenv("ADMIN_PASSWORD", "password1")
    }


@pytest.fixture(scope="session")
def test_user_credentials():
    """Fixture to provide test user credentials from environment."""
    return {
        "username": os.getenv("TEST_USERNAME", "testuser01"),
        "password": os.getenv("TEST_PASSWORD", "pa$word01")
    }
