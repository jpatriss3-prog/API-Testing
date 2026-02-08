"""Tests for the Users API — full CRUD lifecycle."""

import pytest


# ── LIST ────────────────────────────────────────────────────
class TestListUsers:
    def test_returns_200(self, users_api):
        resp = users_api.list_all()
        assert resp.status_code == 200

    def test_returns_list(self, users_api):
        data = users_api.list_all().json()
        assert isinstance(data, list)

    def test_user_has_expected_fields(self, users_api):
        data = users_api.list_all().json()
        if data:
            user = data[0]
            for field in ("id", "user_id", "email", "first_name", "last_name"):
                assert field in user, f"Missing field: {field}"


# ── GET BY ID ───────────────────────────────────────────────
class TestGetUser:
    def test_get_existing_user(self, users_api):
        users = users_api.list_all().json()
        if not users:
            pytest.skip("No users in the database to fetch")
        user_id = users[0]["id"]
        resp = users_api.get_by_id(user_id)
        assert resp.status_code == 200
        assert resp.json()["id"] == user_id

    def test_get_by_user_id_code(self, users_api):
        """Fetch by human-readable user_id like USR-001."""
        users = users_api.list_all().json()
        if not users:
            pytest.skip("No users in the database")
        user_id_code = users[0]["user_id"]
        resp = users_api.get_by_id(user_id_code)
        assert resp.status_code == 200

    def test_get_nonexistent_returns_404(self, users_api):
        resp = users_api.get_by_id("00000000-0000-0000-0000-000000000000")
        assert resp.status_code == 404


# ── CREATE / UPDATE / DELETE (full lifecycle) ───────────────
class TestUserLifecycle:
    def test_create_update_delete(self, users_api):
        # CREATE
        resp = users_api.create(
            email="api-test@example.com",
            first_name="API",
            last_name="Tester",
            city="Test City",
            state="TX",
        )
        assert resp.status_code in (200, 201), f"Create failed: {resp.text}"
        user = resp.json()
        user_id = user["id"]
        assert user["email"] == "api-test@example.com"
        assert user["first_name"] == "API"

        try:
            # UPDATE
            resp = users_api.update(user_id, first_name="Updated", bio="Test bio")
            assert resp.status_code == 200, f"Update failed: {resp.text}"
            assert resp.json()["first_name"] == "Updated"

            # VERIFY UPDATE
            resp = users_api.get_by_id(user_id)
            assert resp.status_code == 200
            assert resp.json()["first_name"] == "Updated"
        finally:
            # DELETE (always clean up)
            resp = users_api.delete(user_id)
            assert resp.status_code == 200, f"Delete failed: {resp.text}"

        # VERIFY DELETE
        resp = users_api.get_by_id(user_id)
        assert resp.status_code == 404
