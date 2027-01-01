import pytest
from app import create_app
from extensions import db
from users import User


# create an isolated application for testing
@pytest.fixture
def test_app():
    app = create_app({
        "TESTING": True,
        "SECRET_KEY": "test-only-secret-key",
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"
    })

    with app.app_context():

        # create temporary database tables
        db.create_all()

        yield app

        # remove test data and database tables
        db.session.remove()
        db.drop_all()