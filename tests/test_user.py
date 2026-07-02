"""Comprehensive tests for User model."""

import pytest

from src.models.user import User


class TestUserCreation:
    def test_basic_creation(self):
        user = User(username="john", email="john@example.com")
        assert user.username == "john"
        assert user.email == "john@example.com"
        assert user.is_active is True
        assert user.roles == []
        assert user.bio is None

    def test_empty_username_raises(self):
        with pytest.raises(ValueError, match="Username cannot be empty"):
            User(username="", email="test@example.com")

    def test_empty_email_raises(self):
        with pytest.raises(ValueError, match="Email cannot be empty"):
            User(username="john", email="")

    def test_with_optional_fields(self):
        user = User(
            username="jane",
            email="jane@example.com",
            roles=["admin"],
            bio="A developer",
        )
        assert user.roles == ["admin"]
        assert user.bio == "A developer"


class TestUserDisplayName:
    def test_display_name(self):
        user = User(username="john", email="john@example.com")
        assert user.display_name == "John"

    def test_display_name_already_capitalized(self):
        user = User(username="John", email="john@example.com")
        assert user.display_name == "John"


class TestUserRoles:
    def test_add_role(self):
        user = User(username="john", email="john@example.com")
        user.add_role("admin")
        assert "admin" in user.roles

    def test_add_duplicate_role(self):
        user = User(username="john", email="john@example.com")
        user.add_role("admin")
        user.add_role("admin")
        assert user.roles.count("admin") == 1

    def test_remove_role(self):
        user = User(username="john", email="john@example.com", roles=["admin"])
        user.remove_role("admin")
        assert "admin" not in user.roles

    def test_remove_nonexistent_role(self):
        user = User(username="john", email="john@example.com")
        user.remove_role("admin")
        assert user.roles == []

    def test_has_role(self):
        user = User(username="john", email="john@example.com", roles=["admin"])
        assert user.has_role("admin") is True
        assert user.has_role("user") is False


class TestUserActivation:
    def test_deactivate(self):
        user = User(username="john", email="john@example.com")
        user.deactivate()
        assert user.is_active is False

    def test_activate(self):
        user = User(username="john", email="john@example.com", is_active=False)
        user.activate()
        assert user.is_active is True


class TestUserToDict:
    def test_to_dict(self):
        user = User(username="john", email="john@example.com", roles=["admin"])
        result = user.to_dict()
        assert result["username"] == "john"
        assert result["email"] == "john@example.com"
        assert result["is_active"] is True
        assert result["roles"] == ["admin"]
        assert result["bio"] is None
        assert "created_at" in result
