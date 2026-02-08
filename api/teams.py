"""Teams API wrapper (nested under submissions)."""

from .client import APIClient
from config import SUBMISSIONS_URL


class TeamsAPI:
    """Manage team members on a submission."""

    def __init__(self):
        self.client = APIClient(SUBMISSIONS_URL)

    def _team_path(self, submission_id: str, member_id: str = None) -> str:
        path = f"{submission_id}/team"
        if member_id:
            path = f"{path}/{member_id}"
        return path

    # ── Read ─────────────────────────────────────────────
    def list_members(self, submission_id: str):
        """GET /submissions/:id/team — list team members."""
        return self.client.get(self._team_path(submission_id))

    # ── Create ───────────────────────────────────────────
    def add_member(self, submission_id: str, user_id: str, role_id: str):
        """POST /submissions/:id/team — add a team member."""
        return self.client.post(
            self._team_path(submission_id),
            json={"user_id": user_id, "role_id": role_id},
        )

    # ── Update ───────────────────────────────────────────
    def update_role(self, submission_id: str, member_id: str, role_id: str):
        """PUT /submissions/:id/team/:member_id — change a member's role."""
        return self.client.put(
            self._team_path(submission_id, member_id),
            json={"role_id": role_id},
        )

    # ── Delete ───────────────────────────────────────────
    def remove_member(self, submission_id: str, member_id: str):
        """DELETE /submissions/:id/team/:member_id — remove a team member."""
        return self.client.delete(self._team_path(submission_id, member_id))
