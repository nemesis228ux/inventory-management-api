import pytest
from app import create_app
from extensions import db
from models.user import User

@pytest.fixture
def app():
    """Créer une instance spéciale de l'app pour les tests"""
    app = create_app()

    # ⚡ Override la config de prod (MySQL) par SQLite en mémoire
    app.config.update({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",  # DB temporaire
        "JWT_SECRET_KEY": "test-secret"  # clé JWT spécifique aux tests
    })

    with app.app_context():
        db.create_all()   # setup DB
        yield app         # retourne l'app aux tests
        db.drop_all()     # teardown DB


@pytest.fixture
def client(app):
    """Créer un client de test pour simuler les requêtes HTTP"""
    return app.test_client()


@pytest.fixture
def test_user(app):
    """Créer un user de test dans la DB temporaire"""
    with app.app_context():
        user = User(username="testUser")
        user.set_password("1234")  # mot de passe hashé
        db.session.add(user)
        db.session.commit()
        return user