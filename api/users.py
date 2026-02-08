"""Users API wrapper."""

from .client import APIClient
from config import USERS_URL


class UsersAPI:
    """CRUD operations for users."""

    def __init__(self):
        self.client = APIClient(USERS_URL)

    # ── Read ─────────────────────────────────────────────
    def list_all(self):
        """GET /users — list all users."""
        return self.client.get()

    def get_by_id(self, user_id: str):
        """GET /users/:id — get a user by UUID or user_id (e.g. USR-001)."""
        return self.client.get(user_id)

    # ── Create ───────────────────────────────────────────
    def create(self, email: str, **optional_fields):
        """POST /users — create a new user.

        Required: email
        Optional: first_name, last_name, phone, username, bio,
                  address_line1, city, state, postal_code, country
        """
        body = {"email": email, **optional_fields}
        return self.client.post(json=body)

    # ── Update ───────────────────────────────────────────
    def update(self, user_id: str, **fields):
        """PUT /users/:id — update a user.

        Pass any combination of: email, first_name, last_name, phone, bio, etc.
        """
        return self.client.put(user_id, json=fields)

    # ── Delete ───────────────────────────────────────────
    def delete(self, user_id: str):
        """DELETE /users/:id — delete a user and their avatar."""
        return self.client.delete(user_id)
