import pytest

from app import create_app
from app.tasks import reset_store


@pytest.fixture
def app():
    reset_store()
    application = create_app({"TESTING": True})
    yield application
    reset_store()


@pytest.fixture
def client(app):
    return app.test_client()
