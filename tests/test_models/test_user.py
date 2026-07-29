from app.models.user import User

def test_user_model():
    u = User(
        email="test@example.com",
        username="testuser",
        hashed_password="hashed"
    )
    assert u.email == "test@example.com"
    assert u.username == "testuser"
