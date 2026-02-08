"""Tests for the Submissions API — full CRUD lifecycle."""

import pytest


# ── LIST ────────────────────────────────────────────────────
class TestListSubmissions:
    def test_returns_200(self, submissions_api):
        resp = submissions_api.list_all()
        assert resp.status_code == 200

    def test_returns_list(self, submissions_api):
        data = submissions_api.list_all().json()
        assert isinstance(data, list)

    def test_submission_has_expected_fields(self, submissions_api):
        data = submissions_api.list_all().json()
        if data:
            sub = data[0]
            for field in ("id", "record_id", "title", "status"):
                assert field in sub, f"Missing field: {field}"

    def test_filter_by_status(self, submissions_api):
        resp = submissions_api.list_all(status="Submitted")
        assert resp.status_code == 200
        for sub in resp.json():
            assert sub["status"] == "Submitted"

    def test_search(self, submissions_api):
        # Just verify the endpoint accepts the search param and returns 200
        resp = submissions_api.list_all(search="test")
        assert resp.status_code == 200


# ── GET BY ID ───────────────────────────────────────────────
class TestGetSubmission:
    def test_get_existing_submission(self, submissions_api):
        subs = submissions_api.list_all().json()
        if not subs:
            pytest.skip("No submissions in the database")
        sub_id = subs[0]["id"]
        resp = submissions_api.get_by_id(sub_id)
        assert resp.status_code == 200
        assert resp.json()["id"] == sub_id

    def test_get_nonexistent_returns_404(self, submissions_api):
        resp = submissions_api.get_by_id("00000000-0000-0000-0000-000000000000")
        assert resp.status_code == 404


# ── CREATE / UPDATE / DELETE (full lifecycle) ───────────────
class TestSubmissionLifecycle:
    def test_create_update_delete(self, submissions_api):
        # CREATE
        resp = submissions_api.create(
            title="API Test Submission",
            description="Created by automated test suite",
            status="Draft",
        )
        assert resp.status_code in (200, 201), f"Create failed: {resp.text}"
        sub = resp.json()
        sub_id = sub["id"]
        assert sub["title"] == "API Test Submission"
        assert sub["status"] == "Draft"

        try:
            # UPDATE
            resp = submissions_api.update(
                sub_id,
                title="Updated Test Submission",
                status="Submitted",
            )
            assert resp.status_code == 200, f"Update failed: {resp.text}"
            assert resp.json()["title"] == "Updated Test Submission"
            assert resp.json()["status"] == "Submitted"

            # VERIFY UPDATE
            resp = submissions_api.get_by_id(sub_id)
            assert resp.status_code == 200
            assert resp.json()["title"] == "Updated Test Submission"
        finally:
            # DELETE (always clean up)
            resp = submissions_api.delete(sub_id)
            assert resp.status_code == 200, f"Delete failed: {resp.text}"

        # VERIFY DELETE
        resp = submissions_api.get_by_id(sub_id)
        assert resp.status_code == 404
