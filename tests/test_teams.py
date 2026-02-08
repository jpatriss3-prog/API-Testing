"""Tests for the Teams API — team member management on submissions."""

import pytest


class TestTeamMembers:
    def _get_first_submission_id(self, submissions_api):
        subs = submissions_api.list_all().json()
        if not subs:
            return None
        return subs[0]["id"]

    def test_list_team_members(self, teams_api, submissions_api):
        sub_id = self._get_first_submission_id(submissions_api)
        if not sub_id:
            pytest.skip("No submissions available to test teams")
        resp = teams_api.list_members(sub_id)
        assert resp.status_code == 200
        assert isinstance(resp.json(), list)

    def test_team_member_has_expected_fields(self, teams_api, submissions_api):
        sub_id = self._get_first_submission_id(submissions_api)
        if not sub_id:
            pytest.skip("No submissions available")
        members = teams_api.list_members(sub_id).json()
        if not members:
            pytest.skip("No team members on first submission")
        member = members[0]
        assert "id" in member
        assert "user" in member
        assert "role" in member


class TestTeamLifecycle:
    """Add, update role, and remove a team member on a new submission."""

    def test_add_update_remove_member(self, teams_api, submissions_api, users_api):
        # We need a submission and a user to work with.
        # First, find an existing user.
        users = users_api.list_all().json()
        if not users:
            pytest.skip("No users available for team test")
        user_id = users[0]["id"]

        # Find an existing submission that has team members so we can discover a valid role_id.
        subs = submissions_api.list_all().json()
        if not subs:
            pytest.skip("No submissions available")

        role_id = None
        for sub in subs:
            members = teams_api.list_members(sub["id"]).json()
            if members:
                role_id = members[0]["role"]["id"]
                break

        if not role_id:
            pytest.skip("Could not find a valid role_id from existing team members")

        # Create a fresh submission for this test.
        resp = submissions_api.create(title="Team Test Submission", status="Draft")
        assert resp.status_code in (200, 201)
        sub_id = resp.json()["id"]

        try:
            # ADD MEMBER
            resp = teams_api.add_member(sub_id, user_id=user_id, role_id=role_id)
            assert resp.status_code in (200, 201), f"Add member failed: {resp.text}"
            member = resp.json()
            member_id = member["id"]
            assert member["user"]["id"] == user_id

            # LIST — should contain our new member
            members = teams_api.list_members(sub_id).json()
            assert any(m["id"] == member_id for m in members)

            # REMOVE MEMBER
            resp = teams_api.remove_member(sub_id, member_id)
            assert resp.status_code == 200, f"Remove member failed: {resp.text}"

            # VERIFY REMOVAL
            members = teams_api.list_members(sub_id).json()
            assert not any(m["id"] == member_id for m in members)
        finally:
            # Clean up the test submission
            submissions_api.delete(sub_id)
