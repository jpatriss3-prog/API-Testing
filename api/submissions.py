"""Submissions API wrapper."""

from .client import APIClient
from config import SUBMISSIONS_URL


class SubmissionsAPI:
    """CRUD operations for submissions."""

    def __init__(self):
        self.client = APIClient(SUBMISSIONS_URL)

    # ── Read ─────────────────────────────────────────────
    def list_all(self, team_member: str = None, status: str = None, search: str = None):
        """GET /submissions — list submissions with optional filters."""
        params = {}
        if team_member:
            params["team_member"] = team_member
        if status:
            params["status"] = status
        if search:
            params["search"] = search
        return self.client.get(params=params)

    def get_by_id(self, submission_id: str):
        """GET /submissions/:id — get a single submission."""
        return self.client.get(submission_id)

    # ── Create ───────────────────────────────────────────
    def create(self, title: str, submission_date: str = None,
               description: str = None, status: str = None):
        """POST /submissions — create a new submission."""
        body = {"title": title}
        if submission_date:
            body["submission_date"] = submission_date
        if description:
            body["description"] = description
        if status:
            body["status"] = status
        return self.client.post(json=body)

    # ── Update ───────────────────────────────────────────
    def update(self, submission_id: str, **fields):
        """PUT /submissions/:id — update a submission.

        Pass any combination of: title, description, status, submission_date.
        """
        return self.client.put(submission_id, json=fields)

    # ── Delete ───────────────────────────────────────────
    def delete(self, submission_id: str):
        """DELETE /submissions/:id — delete a submission."""
        return self.client.delete(submission_id)
