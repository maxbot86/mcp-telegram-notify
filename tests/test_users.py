from app.db import add_user, list_users

def test_add_user():
    result = add_user("Test", "123", "a@b.com","mmansilla")
    assert "agregado" in result

def test_list_users():
    users = list_users()
    assert "Test" in users
