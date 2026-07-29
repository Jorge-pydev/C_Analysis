
# tests/conftest.py
import importlib
import pytest
from fastapi.testclient import TestClient

# Test DB (SQLite)
from app.database.test_connection import engine_test, SessionTest

# Parchea el módulo real de conexión para que use el engine/session de test
import app.database.connection as dbconn
importlib.reload(dbconn)
dbconn.engine = engine_test
dbconn.SessionLocal = SessionTest

# Importa Base y get_db desde tu módulo de conexión (los modelos usan esto)
from app.database.connection import Base, get_db

# Importa la app después de parchear la conexión
from app.main import app

# IMPORTANTE: importamos el modelo User aquí, pero solo después de parchear SessionLocal
# para que cualquier operación con el modelo use la DB de test.
from app.models.user import User  # ajusta si tu modelo está en otra ruta


@pytest.fixture(scope="session", autouse=True)
def prepare_db_and_user():
    """
    1) Crea tablas en SQLite de test.
    2) Inserta un usuario de prueba (admin).
    3) Sobrescribe get_db, get_current_user y get_current_admin para devolver ese usuario.
    """
    # 1) crear tablas
    Base.metadata.create_all(bind=engine_test)

    # 2) crear usuario de prueba en la BD de test
    session = SessionTest()
    try:
        # Ajusta los campos según tu modelo User
        # Si tu User tiene campos obligatorios distintos, añade aquí los que necesites.
        test_user = User(username="test", email="test@example.com", is_admin=True)
        # Si tu modelo tiene password hashing o campos obligatorios, puedes setear valores mínimos.
        session.add(test_user)
        session.commit()
        session.refresh(test_user)
    except Exception:
        session.rollback()
        session.close()
        Base.metadata.drop_all(bind=engine_test)
        raise

    # 3) override get_db para usar SessionTest
    def _override_get_db():
        db = SessionTest()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = _override_get_db

    # 4) override auth deps: get_current_user and get_current_admin
    # Import aquí para evitar import-time cycles; si no existen, se ignoran.
    try:
        from app.core.deps import get_current_user, get_current_admin
    except Exception:
        get_current_user = None
        get_current_admin = None

    # Funciones que devuelven la instancia real de User creada arriba
    def _fake_current_user():
        return test_user

    def _fake_current_admin():
        return test_user

    if get_current_user is not None:
        app.dependency_overrides[get_current_user] = _fake_current_user
    if get_current_admin is not None:
        app.dependency_overrides[get_current_admin] = _fake_current_admin

    yield  # tests run here

    # cleanup: cerrar sesión, borrar tablas y quitar overrides
    session.close()
    app.dependency_overrides.pop(get_db, None)
    if get_current_user is not None:
        app.dependency_overrides.pop(get_current_user, None)
    if get_current_admin is not None:
        app.dependency_overrides.pop(get_current_admin, None)
    Base.metadata.drop_all(bind=engine_test)


@pytest.fixture(scope="session")
def client():
    return TestClient(app)


@pytest.fixture
def db_session():
    """Fixture para tests que necesiten la sesión directamente."""
    session = SessionTest()
    try:
        yield session
    finally:
        session.close()
