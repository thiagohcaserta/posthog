import pytest


@pytest.fixture(autouse=True)
def posthog_code_oauth_app():
    """Override parent autouse fixture — pure unit tests don't need the DB."""
    yield None
